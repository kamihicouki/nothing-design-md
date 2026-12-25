#!/usr/bin/env python3
"""Daily Nothing Japan (jp.nothing.tech) sync powered by Hermes Agent (Google AI Ultra OAuth).

Zero external Python dependencies (stdlib only).
Designed to run via `hermes cron` (`--no-agent --deliver telegram --no-wrap-response`):
- Always prints a concise Japanese daily report to stdout (delivered directly to Telegram).
- Persists machine-readable status to `~/.hermes/state/nothing-design-sync-status.json`
  so Hermes on Telegram can answer status queries anytime.
- Minor changes (price / sale / stock): auto-commits & pushes to `main`, syncs Hermes skill.
- Major changes (new product / new support model / Nothing OS update): invokes
  `hermes chat --oneshot --provider google-ai-ultra` to propose DESIGN.md token & prose
  updates, validates output, and opens a GitHub PR via `gh pr create`.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

UA = "nothing-design-md-bot/2.1 (+https://github.com/kamihicouki/nothing-design-md)"
BASE_URL = "https://jp.nothing.tech"
REPO_SLUG = "kamihicouki/nothing-design-md"
JST = dt.timezone(dt.timedelta(hours=9))

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SNAPSHOT_PATH = DATA_DIR / "nothing_jp_snapshot.json"
DIFF_PATH = DATA_DIR / "last_diff.md"
PR_BODY_PATH = DATA_DIR / "pr_body.md"
DESIGN_MD_PATH = ROOT / "DESIGN.md"

HERMES_HOME = Path(os.environ.get("HERMES_HOME", str(Path.home() / ".hermes")))
HERMES_BIN = os.environ.get("HERMES_BIN", str(Path.home() / ".local/bin/hermes"))
HERMES_SKILL_DIR = HERMES_HOME / "skills" / "creative" / "nothing-design-system"
STATUS_JSON_PATH = HERMES_HOME / "state" / "nothing-design-sync-status.json"


def fetch(url: str, timeout: int = 25) -> tuple[int, str, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Accept-Language": "ja,en;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.geturl(), resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        return exc.code, url, ""
    except Exception as exc:  # noqa: BLE001
        return -1, url, str(exc)


def parse_locs(xml_text: str) -> list[str]:
    return [m.strip() for m in re.findall(r"<loc>(.*?)</loc>", xml_text)]


def strip_html(html: str, limit: int = 5000) -> str:
    cleaned = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S | re.I)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned[:limit]


def extract_json_ld(html: str) -> list[dict[str, Any]]:
    blocks = re.findall(
        r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        html,
        flags=re.S | re.I,
    )
    out: list[dict[str, Any]] = []
    for block in blocks:
        try:
            parsed = json.loads(block.strip())
            if isinstance(parsed, dict):
                out.append(parsed)
            elif isinstance(parsed, list):
                out.extend(x for x in parsed if isinstance(x, dict))
        except json.JSONDecodeError:
            continue
    return out


def extract_product(url: str) -> dict[str, Any]:
    status, final_url, html = fetch(url)
    slug = url.rstrip("/").split("/")[-1]
    record: dict[str, Any] = {
        "slug": slug,
        "url": url,
        "final_url": final_url,
        "http_status": status,
        "name": slug,
        "price_jpy": None,
        "availability": "Unknown",
        "sku": None,
        "image": None,
        "description": "",
        "page_excerpt": "",
    }
    if status != 200 or not html:
        return record

    m_title = re.search(r"<title[^>]*>(.*?)</title>", html, flags=re.S | re.I)
    if m_title:
        record["html_title"] = re.sub(r"\s+", " ", m_title.group(1)).strip()

    record["page_excerpt"] = strip_html(html, limit=2500)

    for ld in extract_json_ld(html):
        if ld.get("@type") == "Product":
            record["name"] = ld.get("name") or record["name"]
            record["description"] = (ld.get("description") or "").strip()[:600]
            record["sku"] = ld.get("sku") or ld.get("gtin13")
            img = ld.get("image")
            if isinstance(img, list) and img:
                record["image"] = img[0] if isinstance(img[0], str) else img[0].get("url")
            elif isinstance(img, str):
                record["image"] = img
            offers = ld.get("offers")
            if isinstance(offers, list) and offers:
                offers = offers[0]
            if isinstance(offers, dict):
                price = offers.get("price") or offers.get("lowPrice")
                if price is not None:
                    try:
                        record["price_jpy"] = int(float(str(price)))
                    except ValueError:
                        record["price_jpy"] = str(price)
                avail = str(offers.get("availability", ""))
                if "InStock" in avail:
                    record["availability"] = "InStock"
                elif "OutOfStock" in avail:
                    record["availability"] = "OutOfStock"
            break

    return record


def extract_collection_slugs(url: str) -> list[str]:
    status, _, html = fetch(url)
    if status != 200 or not html:
        return []
    return sorted(set(re.findall(r'href=["\']/products/([a-zA-Z0-9_-]+)', html)))


def extract_support_models() -> list[str]:
    status, _, html = fetch(f"{BASE_URL}/pages/support-product-help")
    if status != 200 or not html:
        return []
    cleaned = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S | re.I)
    cleaned = re.sub(r"<[^>]+>", "\n", cleaned)
    return sorted(
        {
            line.strip()
            for line in cleaned.splitlines()
            if re.match(r"^(Nothing |CMF )[A-Za-z0-9 ()+-]{2,40}$", line.strip())
        }
    )


def extract_nothing_os() -> dict[str, Any]:
    url = f"{BASE_URL}/nothing-os"
    status, _, html = fetch(url)
    if status != 200 or not html:
        return {"url": url, "http_status": status, "version_label": "", "content_hash": "", "excerpt": ""}

    m_title = re.search(r"<title[^>]*>(.*?)</title>", html, flags=re.S | re.I)
    title = re.sub(r"\s+", " ", m_title.group(1)).strip() if m_title else ""
    m_ver = re.search(r"Nothing OS\s*\d+(?:\.\d+)?", title + " " + html[:4000], flags=re.I)
    version_label = m_ver.group(0) if m_ver else title
    excerpt = strip_html(html, limit=4000)
    content_hash = hashlib.sha256(excerpt.encode("utf-8")).hexdigest()[:16]
    return {
        "url": url,
        "http_status": status,
        "version_label": version_label,
        "content_hash": content_hash,
        "excerpt": excerpt,
    }


def build_snapshot() -> dict[str, Any]:
    now_jst = dt.datetime.now(JST).strftime("%Y-%m-%d %H:%M JST")
    st, _, root_xml = fetch(f"{BASE_URL}/sitemap.xml")
    if st != 200:
        raise RuntimeError(f"Failed to fetch sitemap.xml: HTTP {st}")

    sub_sitemaps = parse_locs(root_xml)
    product_urls: list[str] = []
    collection_urls: list[str] = []
    for sm in sub_sitemaps:
        sm_st, _, sm_xml = fetch(sm)
        if sm_st != 200:
            continue
        locs = parse_locs(sm_xml)
        if "/products/" in sm:
            product_urls.extend(locs)
        elif "/collections/" in sm:
            collection_urls.extend(locs)

    products: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = [pool.submit(extract_product, u) for u in sorted(set(product_urls))]
        for fut in as_completed(futs):
            products.append(fut.result())
    products.sort(key=lambda x: x["slug"])

    shop_all_slugs = extract_collection_slugs(f"{BASE_URL}/collections/shop-all")
    sale_slugs = extract_collection_slugs(f"{BASE_URL}/collections/sale")
    support_models = extract_support_models()
    nothing_os = extract_nothing_os()

    for p in products:
        p["in_shop_all"] = p["slug"] in shop_all_slugs
        p["on_sale"] = p["slug"] in sale_slugs

    return {
        "synced_at_jst": now_jst,
        "source": BASE_URL,
        "counts": {
            "sitemap_products": len(products),
            "shop_all_products": len(shop_all_slugs),
            "sale_products": len(sale_slugs),
            "support_guide_models": len(support_models),
        },
        "nothing_os": {
            "url": nothing_os["url"],
            "version_label": nothing_os["version_label"],
            "content_hash": nothing_os["content_hash"],
        },
        "_nothing_os_excerpt": nothing_os["excerpt"],
        "collections": sorted(set(collection_urls)),
        "support_guide_models": support_models,
        "products": products,
    }


def compute_diff(old: dict[str, Any] | None, new: dict[str, Any]) -> dict[str, Any]:
    if not old:
        return {
            "minor_changes": [
                f"- 初回スナップショット生成: サイトマップ **{new['counts']['sitemap_products']}製品** / "
                f"サポート登録 **{new['counts']['support_guide_models']}機種** / OS `{new['nothing_os']['version_label']}`"
            ],
            "major_changes": [],
            "new_products": [],
            "new_support_models": [],
            "os_changed": False,
        }

    minor: list[str] = []
    major: list[str] = []
    new_products: list[dict[str, Any]] = []
    new_support_models: list[str] = []
    os_changed = False

    old_map = {p["slug"]: p for p in old.get("products", [])}
    new_map = {p["slug"]: p for p in new.get("products", [])}

    for slug in sorted(set(new_map) - set(old_map)):
        p = new_map[slug]
        new_products.append(p)
        major.append(f"- **新製品**: `{p['name']}` (`{slug}`) — ¥{p['price_jpy']} ({p['availability']})")

    for slug in sorted(set(old_map) - set(new_map)):
        p = old_map[slug]
        minor.append(f"- **掲載終了**: `{p['name']}` (`{slug}`)")

    for slug in sorted(set(old_map) & set(new_map)):
        o, n = old_map[slug], new_map[slug]
        if o.get("price_jpy") != n.get("price_jpy"):
            minor.append(f"- **価格変更**: `{n['name']}`: ¥{o.get('price_jpy')} → ¥{n.get('price_jpy')}")
        if o.get("availability") != n.get("availability"):
            minor.append(f"- **在庫変動**: `{n['name']}`: {o.get('availability')} → {n.get('availability')}")
        if o.get("on_sale") != n.get("on_sale"):
            minor.append(f"- **セール変動**: `{n['name']}`: on_sale={o.get('on_sale')} → {n.get('on_sale')}")

    old_sup = set(old.get("support_guide_models", []))
    new_sup = set(new.get("support_guide_models", []))
    for m in sorted(new_sup - old_sup):
        new_support_models.append(m)
        major.append(f"- **サポート新規登録（新機種/外部チャネル）**: `{m}`")

    old_os = old.get("nothing_os") or {}
    new_os = new.get("nothing_os") or {}
    if old_os and (
        old_os.get("version_label") != new_os.get("version_label")
        or old_os.get("content_hash") != new_os.get("content_hash")
    ):
        os_changed = True
        major.append(
            f"- **Nothing OS 更新検知**: `{old_os.get('version_label')}` ({old_os.get('content_hash')}) "
            f"→ `{new_os.get('version_label')}` ({new_os.get('content_hash')})"
        )

    return {
        "minor_changes": minor,
        "major_changes": major,
        "new_products": new_products,
        "new_support_models": new_support_models,
        "os_changed": os_changed,
    }


def update_auto_sync_block(design_text: str, snapshot: dict[str, Any]) -> str:
    start_tag = "<!-- AUTO-SYNC:START -->"
    end_tag = "<!-- AUTO-SYNC:END -->"
    if start_tag not in design_text or end_tag not in design_text:
        return design_text

    date_str = snapshot["synced_at_jst"].split(" ")[0]
    counts = snapshot["counts"]
    os_label = snapshot["nothing_os"].get("version_label") or "Nothing OS"
    lines = [
        start_tag,
        "## 10. Live Synced Brand & Lineup Snapshot (`jp.nothing.tech`)",
        "",
        f"* **Last Verified Sync (JST)**: `{snapshot['synced_at_jst']}`",
        f"* **Active Sitemap Products**: **{counts['sitemap_products']}** "
        f"(`shop-all`: {counts['shop_all_products']}, `sale`: {counts['sale_products']})",
        f"* **Official Support Guide Models**: **{counts['support_guide_models']}**",
        f"* **Current OS Page**: `{os_label}`",
        "",
        "| Product | Price (JPY) | Status | Sale | URL |",
        "| :--- | ---: | :--- | :--- | :--- |",
    ]
    for p in snapshot["products"]:
        price_str = f"¥{p['price_jpy']:,}" if isinstance(p["price_jpy"], int) else str(p["price_jpy"] or "N/A")
        sale_str = "Sale" if p.get("on_sale") else "-"
        lines.append(f"| `{p['name']}` | {price_str} | {p['availability']} | {sale_str} | [{p['slug']}]({p['url']}) |")
    lines.append(end_tag)

    updated = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        "\n".join(lines),
        design_text,
        flags=re.S,
    )
    updated = re.sub(r"^version:\s*[\d.]+", f"version: {date_str.replace('-', '.')}", updated, count=1, flags=re.M)
    return updated


def enrich_design_md_with_hermes(
    current_design_md: str,
    diff_info: dict[str, Any],
    snapshot: dict[str, Any],
) -> tuple[str | None, str | None, str | None]:
    """Use Hermes Agent (`google-ai-ultra` OAuth) to propose DESIGN.md updates (no API key needed)."""
    if not Path(HERMES_BIN).exists():
        return None, None, None

    evidence_payload = {
        "major_changes": diff_info["major_changes"],
        "new_products": [
            {
                "name": p["name"],
                "slug": p["slug"],
                "url": p["url"],
                "price_jpy": p["price_jpy"],
                "description": p["description"],
                "page_excerpt": p.get("page_excerpt", "")[:1800],
            }
            for p in diff_info["new_products"]
        ],
        "new_support_models": diff_info["new_support_models"],
        "nothing_os_update": {
            "changed": diff_info["os_changed"],
            "version_label": snapshot["nothing_os"].get("version_label"),
            "excerpt": snapshot.get("_nothing_os_excerpt", "")[:2500] if diff_info["os_changed"] else "",
        },
    }

    prompt = f"""You are updating an open-source AI-agent `DESIGN.md` specification for Nothing Technology & CMF by Nothing.
New product(s) or Nothing OS updates were just detected on https://jp.nothing.tech/.

Update `DESIGN.md` ONLY where grounded evidence in NEW_EVIDENCE_JSON introduces new color tokens, typography, OS UI conventions, or hardware-inspired component patterns.

STRICT RULES:
1. Preserve valid YAML frontmatter between leading `---` and `---`.
2. Preserve all 9 canonical sections and keep `<!-- AUTO-SYNC:START --> ... <!-- AUTO-SYNC:END -->` intact.
3. Do NOT invent unverified specs, prices, or hex codes.
4. Output ONLY a single valid JSON object (no markdown fences, no commentary) with keys:
   {{"updated_design_md": "<full updated DESIGN.md>", "pr_title": "<concise PR title>", "pr_body": "<Japanese markdown summary of what changed in DESIGN.md>"}}

=== NEW_EVIDENCE_JSON ===
{json.dumps(evidence_payload, ensure_ascii=False, indent=2)}

=== CURRENT_DESIGN_MD ===
{current_design_md}
"""

    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as tf:
        tf.write(prompt)
        qpath = tf.name

    try:
        proc = subprocess.run(
            [
                HERMES_BIN,
                "chat",
                "--query-file",
                qpath,
                "--oneshot",
                "-Q",
                "--format",
                "text",
                "--provider",
                "google-ai-ultra",
                "-m",
                "gemini-helium",
                "--max-turns",
                "1",
                "--source",
                "cli",
            ],
            capture_output=True,
            text=True,
            timeout=180,
            check=False,
        )
        if proc.returncode != 0:
            return None, None, None
        raw = proc.stdout.strip()
        # Extract JSON object even if wrapped in ```json ... ```
        m_json = re.search(r"\{.*\}", raw, flags=re.S)
        if not m_json:
            return None, None, None
        parsed = json.loads(m_json.group(0))
    except Exception:  # noqa: BLE001
        return None, None, None
    finally:
        Path(qpath).unlink(missing_ok=True)

    candidate_md = parsed.get("updated_design_md", "")
    if (
        not isinstance(candidate_md, str)
        or not candidate_md.lstrip().startswith("---")
        or "<!-- AUTO-SYNC:START -->" not in candidate_md
        or "<!-- AUTO-SYNC:END -->" not in candidate_md
        or len(candidate_md) < len(current_design_md) * 0.6
    ):
        return None, None, None

    return candidate_md, parsed.get("pr_title"), parsed.get("pr_body")


def run_cmd(cmd: list[str], cwd: Path = ROOT, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, check=check)


def sync_hermes_skill() -> bool:
    """Keep local Hermes skill folder synced with the latest DESIGN.md, SKILL.md, CATALOG.md."""
    HERMES_SKILL_DIR.mkdir(parents=True, exist_ok=True)
    for fname in ("DESIGN.md", "SKILL.md", "CATALOG.md"):
        src = ROOT / fname
        if src.exists():
            shutil.copy2(src, HERMES_SKILL_DIR / fname)
    return True


def strip_transient_fields(snapshot: dict[str, Any]) -> dict[str, Any]:
    clean = {k: v for k, v in snapshot.items() if not k.startswith("_")}
    clean["products"] = [
        {k: v for k, v in p.items() if k != "page_excerpt"}
        for p in snapshot.get("products", [])
    ]
    return clean


def save_status(status_obj: dict[str, Any]) -> None:
    STATUS_JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATUS_JSON_PATH.write_text(json.dumps(status_obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-git", action="store_true", help="Only update local files without git push / PR")
    args = parser.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    now_jst = dt.datetime.now(JST).strftime("%Y-%m-%d %H:%M JST")
    date_slug = dt.datetime.now(JST).strftime("%Y%m%d")

    try:
        # Ensure we start cleanly on main when git is enabled
        if not args.no_git and (ROOT / ".git").exists():
            run_cmd(["git", "checkout", "main"], check=False)
            run_cmd(["git", "pull", "--ff-only", "origin", "main"], check=False)

        old_snapshot = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8")) if SNAPSHOT_PATH.exists() else None
        new_snapshot = build_snapshot()
        diff_info = compute_diff(old_snapshot, new_snapshot)
        all_changes = diff_info["major_changes"] + diff_info["minor_changes"]
        counts = new_snapshot["counts"]
        os_ver = new_snapshot["nothing_os"].get("version_label") or "Nothing OS"

        if not all_changes:
            sync_hermes_skill()
            status_obj = {
                "last_run_jst": now_jst,
                "status": "ok",
                "action": "no_change",
                "counts": counts,
                "nothing_os": os_ver,
                "changes": [],
                "url": f"https://github.com/{REPO_SLUG}",
            }
            save_status(status_obj)
            print(
                f"📡 Nothing Design 日次チェック完了 ({now_jst})\n"
                f"・結果: 変更なし（本家と最新一致）\n"
                f"・監視対象: サイトマップ {counts['sitemap_products']}製品 / サポート {counts['support_guide_models']}機種 / {os_ver}\n"
                f"・Hermesスキル: 同期済み"
            )
            return 0

        needs_pr = bool(diff_info["major_changes"])
        SNAPSHOT_PATH.write_text(
            json.dumps(strip_transient_fields(new_snapshot), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        diff_md = f"# Nothing Japan Daily Sync Diff ({now_jst})\n\n" + "\n".join(all_changes) + "\n"
        DIFF_PATH.write_text(diff_md, encoding="utf-8")

        pr_title = f"feat(design): Nothing JP 新製品・OS変更に伴う DESIGN.md 更新 ({date_slug})"
        pr_body = (
            f"## 検知された公式変更 ({now_jst})\n\n"
            + "\n".join(all_changes)
            + "\n\n*Generated by Hermes Agent (`google-ai-ultra` OAuth) on `worker-v3`.*"
        )
        ai_enriched = False

        if DESIGN_MD_PATH.exists():
            design_text = update_auto_sync_block(DESIGN_MD_PATH.read_text(encoding="utf-8"), new_snapshot)
            if needs_pr:
                enriched_md, ai_title, ai_body = enrich_design_md_with_hermes(design_text, diff_info, new_snapshot)
                if enriched_md:
                    ai_enriched = True
                    design_text = update_auto_sync_block(enriched_md, new_snapshot)
                    if ai_title:
                        pr_title = ai_title
                    if ai_body:
                        pr_body = (
                            f"## 検知された公式変更 ({now_jst})\n\n"
                            + "\n".join(all_changes)
                            + "\n\n## Hermes Agent (Google AI Ultra) による DESIGN.md 更新提案\n\n"
                            + ai_body
                            + "\n"
                        )
            DESIGN_MD_PATH.write_text(design_text, encoding="utf-8")

        PR_BODY_PATH.write_text(pr_body, encoding="utf-8")
        sync_hermes_skill()

        action = "local_only"
        result_url = f"https://github.com/{REPO_SLUG}"

        if not args.no_git and (ROOT / ".git").exists():
            if needs_pr:
                branch = f"auto/nothing-design-sync-{date_slug}"
                run_cmd(["git", "checkout", "-B", branch])
                run_cmd(["git", "add", "DESIGN.md", "data/nothing_jp_snapshot.json", "data/last_diff.md", "data/pr_body.md"])
                if run_cmd(["git", "diff", "--cached", "--quiet"], check=False).returncode != 0:
                    run_cmd(["git", "commit", "-m", pr_title])
                    run_cmd(["git", "push", "-u", "origin", branch, "--force"])
                    # Reuse existing open PR for branch if present, else create
                    existing = run_cmd(["gh", "pr", "list", "--head", branch, "--json", "url", "--jq", ".[0].url"], check=False)
                    if existing.stdout.strip():
                        result_url = existing.stdout.strip()
                    else:
                        pr_res = run_cmd(
                            [
                                "gh",
                                "pr",
                                "create",
                                "--base",
                                "main",
                                "--head",
                                branch,
                                "--title",
                                pr_title,
                                "--body-file",
                                str(PR_BODY_PATH),
                            ]
                        )
                        result_url = pr_res.stdout.strip().splitlines()[-1]
                    action = "pr_created"
                run_cmd(["git", "checkout", "main"], check=False)
            else:
                run_cmd(["git", "add", "DESIGN.md", "data/nothing_jp_snapshot.json", "data/last_diff.md"])
                if run_cmd(["git", "diff", "--cached", "--quiet"], check=False).returncode != 0:
                    run_cmd(["git", "commit", "-m", f"chore(sync): update Nothing JP catalog ({date_slug})", "-F", str(DIFF_PATH)])
                    run_cmd(["git", "push", "origin", "main"])
                    sha = run_cmd(["git", "rev-parse", "--short", "HEAD"]).stdout.strip()
                    result_url = f"https://github.com/{REPO_SLUG}/commit/{sha}"
                    action = "auto_committed"

        status_obj = {
            "last_run_jst": now_jst,
            "status": "ok",
            "action": action,
            "ai_enriched": ai_enriched,
            "counts": counts,
            "nothing_os": os_ver,
            "changes": all_changes,
            "url": result_url,
        }
        save_status(status_obj)

        diff_preview = "\n".join(all_changes[:8])
        if len(all_changes) > 8:
            diff_preview += f"\n…ほか {len(all_changes) - 8} 件"

        header = "🚀 Nothing Design 新製品・OS変更検知 → PR自動作成" if action == "pr_created" else "🔄 Nothing Design 日次更新を反映"
        print(
            f"{header} ({now_jst})\n"
            f"・処理: {action}" + (" (Hermes AI Ultra更新案あり)" if ai_enriched else "") + "\n"
            f"・URL: {result_url}\n"
            f"・監視対象: サイトマップ {counts['sitemap_products']}製品 / サポート {counts['support_guide_models']}機種 / {os_ver}\n"
            f"・差分:\n{diff_preview}"
        )
        return 0

    except Exception as exc:  # noqa: BLE001
        save_status({"last_run_jst": now_jst, "status": "error", "error": str(exc)})
        print(f"⚠️ Nothing Design 日次同期エラー ({now_jst})\n{exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
