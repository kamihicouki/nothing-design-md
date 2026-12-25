"""Unit tests for scripts/sync_nothing.py (stdlib unittest only)."""

from __future__ import annotations

import email.message
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import sync_nothing  # noqa: E402


class DummyResponse:
    def __init__(self, body: bytes, status: int = 200, url: str = "https://jp.nothing.tech/", headers: dict[str, str] | None = None):
        self._buf = io.BytesIO(body)
        self.status = status
        self._url = url
        self.headers = email.message.Message()
        for k, v in (headers or {}).items():
            self.headers[k] = v

    def getcode(self) -> int:
        return self.status

    def geturl(self) -> str:
        return self._url

    def read(self, n: int = -1) -> bytes:
        return self._buf.read(n)

    def __enter__(self) -> "DummyResponse":
        return self

    def __exit__(self, *args: object) -> bool:
        return False


class TestJsonLdExtraction(unittest.TestCase):
    def test_graph_recursive_extraction_and_multi_offers(self) -> None:
        html_doc = """
        <html>
          <head>
            <title>Phone (4a) Pro | Nothing JP</title>
            <script type="application/ld+json">
            {
              "@context": "https://schema.org",
              "@graph": [
                {"@type": "WebSite", "name": "Nothing Japan"},
                [
                  {
                    "@type": "Product",
                    "name": "Phone&nbsp;(4a) Pro",
                    "sku": "6974434228252",
                    "description": "Aluminium&amp;Glyph Matrix",
                    "image": [{"url": "https://cdn.example/phone4apro.png"}],
                    "offers": [
                      {
                        "@type": "Offer",
                        "price": "89800.0",
                        "priceCurrency": "JPY",
                        "availability": "https://schema.org/OutOfStock"
                      },
                      {
                        "@type": "Offer",
                        "price": "79800.0",
                        "priceCurrency": "JPY",
                        "availability": "https://schema.org/InStock"
                      }
                    ]
                  }
                ]
              ]
            }
            </script>
          </head>
          <body><main><h1>Phone (4a) Pro</h1></main></body>
        </html>
        """
        rec = sync_nothing.extract_product_from_html(
            "https://jp.nothing.tech/products/phone-4a-pro",
            "https://jp.nothing.tech/products/phone-4a-pro",
            200,
            html_doc,
        )
        self.assertEqual(rec["name"], "Phone (4a) Pro")
        self.assertEqual(rec["price_jpy"], 79800)
        self.assertEqual(rec["availability"], "InStock")
        self.assertEqual(rec["sku"], "6974434228252")
        self.assertEqual(rec["image"], "https://cdn.example/phone4apro.png")
        self.assertEqual(rec["description"], "Aluminium&Glyph Matrix")

    def test_preorder_and_backorder_normalization(self) -> None:
        self.assertEqual(sync_nothing.normalize_availability("https://schema.org/PreOrder"), "PreOrder")
        self.assertEqual(sync_nothing.normalize_availability("http://schema.org/BackOrder"), "BackOrder")
        self.assertEqual(sync_nothing.normalize_availability("https://schema.org/OutOfStock"), "OutOfStock")
        self.assertEqual(sync_nothing.normalize_availability("https://schema.org/InStock"), "InStock")
        self.assertEqual(sync_nothing.normalize_availability(""), "Unknown")


class TestSupportModelParser(unittest.TestCase):
    def test_nbsp_and_entity_normalization(self) -> None:
        html_doc = """
        <html><body>
          <div>Nothing&nbsp;Phone&nbsp;(2)</div>
          <div>Nothing\u00a0Phone\u00a0(2a)</div>
          <div>Nothing&nbsp;Phone (3)</div>
          <div>Nothing&#160;Phone (3a)</div>
          <div>Nothing&nbsp;Phone&nbsp;(3a)&nbsp;Lite</div>
          <div>CMF&nbsp;Buds&nbsp;2</div>
          <script>const x = "Nothing Fake 99";</script>
        </body></html>
        """
        models = sync_nothing.parse_support_models_from_html(html_doc)
        self.assertEqual(
            models,
            [
                "CMF Buds 2",
                "Nothing Phone (2)",
                "Nothing Phone (2a)",
                "Nothing Phone (3)",
                "Nothing Phone (3a)",
                "Nothing Phone (3a) Lite",
            ],
        )


class TestHttpRetryAndLimits(unittest.TestCase):
    def test_retry_on_503_then_success(self) -> None:
        sleeps: list[float] = []
        hdrs = email.message.Message()
        hdrs["Retry-After"] = "2"
        err503 = urllib.error.HTTPError("https://jp.nothing.tech/", 503, "Service Unavailable", hdrs, None)

        side_effects = [err503, err503, DummyResponse(b"ok-body", status=200)]
        with mock.patch("urllib.request.urlopen", side_effect=side_effects):
            status, _, body = sync_nothing.fetch("https://jp.nothing.tech/", max_retries=3, sleep_fn=sleeps.append)

        self.assertEqual(status, 200)
        self.assertEqual(body, "ok-body")
        self.assertEqual(sleeps, [2.0, 2.0])

    def test_retry_exhausted_returns_503(self) -> None:
        sleeps: list[float] = []
        err503 = urllib.error.HTTPError("https://jp.nothing.tech/", 503, "Service Unavailable", email.message.Message(), None)
        with mock.patch("urllib.request.urlopen", side_effect=[err503, err503, err503, err503]):
            status, _, _ = sync_nothing.fetch("https://jp.nothing.tech/", max_retries=3, sleep_fn=sleeps.append)
        self.assertEqual(status, 503)
        self.assertEqual(sleeps, [1.0, 2.0, 4.0])

    def test_response_size_cap(self) -> None:
        big = DummyResponse(b"x" * 200, status=200)
        with mock.patch("urllib.request.urlopen", return_value=big):
            status, _, body = sync_nothing.fetch("https://jp.nothing.tech/", max_bytes=100)
        self.assertEqual(status, -2)
        self.assertIn("response_too_large", body)


class TestQualityGateFailClosed(unittest.TestCase):
    def _make_snapshot(self, n_products: int = 10, price_ok: int = 10, avail_ok: int = 10, support_cnt: int = 10) -> dict:
        products = []
        for i in range(n_products):
            products.append(
                {
                    "slug": f"prod-{i}",
                    "url": f"https://jp.nothing.tech/products/prod-{i}",
                    "http_status": 200,
                    "name": f"Nothing Product {i}",
                    "price_jpy": 10000 if i < price_ok else None,
                    "availability": "InStock" if i < avail_ok else "Unknown",
                    "in_shop_all": True,
                    "on_sale": False,
                }
            )
        return {
            "synced_at_jst": "2026-12-25 18:00 JST",
            "counts": {
                "sitemap_products": n_products,
                "shop_all_products": n_products,
                "sale_products": 1,
                "support_guide_models": support_cnt,
            },
            "nothing_os": {"url": "https://jp.nothing.tech/nothing-os", "version_label": "Nothing OS 5.0", "content_hash": "abcdef1234567890"},
            "_page_statuses": {
                "sitemap_xml": 200,
                "product_sitemaps_total": 1,
                "product_sitemaps_ok": 1,
                "shop_all": 200,
                "sale": 200,
                "support": 200,
                "nothing_os": 200,
            },
            "support_guide_models": [f"Nothing Model {i}" for i in range(support_cnt)],
            "products": products,
        }

    def test_healthy_snapshot_passes(self) -> None:
        snap = self._make_snapshot(10, 10, 10, 10)
        gate = sync_nothing.evaluate_quality_gate(snap, snap)
        self.assertTrue(gate["passed"])
        self.assertEqual(gate["status"], "ok")
        self.assertEqual(gate["coverage"]["price_rate"], 1.0)

    def test_low_price_rate_fails_closed_partial(self) -> None:
        snap = self._make_snapshot(10, price_ok=5, avail_ok=10, support_cnt=10)
        gate = sync_nothing.evaluate_quality_gate(snap, None)
        self.assertFalse(gate["passed"])
        self.assertEqual(gate["status"], "partial")
        self.assertTrue(any("price extraction rate" in i for i in gate["issues"]))

    def test_sharp_drop_fails_closed(self) -> None:
        old = self._make_snapshot(30, 30, 30, 32)
        new = self._make_snapshot(10, 10, 10, 32)
        gate = sync_nothing.evaluate_quality_gate(new, old)
        self.assertFalse(gate["passed"])
        self.assertEqual(gate["status"], "partial")
        self.assertTrue(any("dropped sharply" in i for i in gate["issues"]))

    def test_zero_products_or_sitemap_failure_is_failed(self) -> None:
        snap = self._make_snapshot(0, 0, 0, 0)
        snap["_page_statuses"]["sitemap_xml"] = 503
        gate = sync_nothing.evaluate_quality_gate(snap, None)
        self.assertFalse(gate["passed"])
        self.assertEqual(gate["status"], "failed")


class TestDiffDetection(unittest.TestCase):
    def test_support_removal_and_shop_all_change(self) -> None:
        old = {
            "counts": {"sitemap_products": 1, "support_guide_models": 2},
            "nothing_os": {"version_label": "Nothing OS 5.0", "content_hash": "aaa"},
            "support_guide_models": ["Nothing Phone (2)", "Nothing Phone (3)"],
            "products": [
                {
                    "slug": "phone-3",
                    "name": "Phone (3)",
                    "price_jpy": 99800,
                    "availability": "InStock",
                    "on_sale": True,
                    "in_shop_all": True,
                }
            ],
        }
        new = {
            "counts": {"sitemap_products": 2, "support_guide_models": 2},
            "nothing_os": {"version_label": "Nothing OS 5.0", "content_hash": "aaa"},
            "support_guide_models": ["Nothing Phone (3)", "Nothing Phone (5)"],
            "products": [
                {
                    "slug": "phone-3",
                    "name": "Phone (3)",
                    "price_jpy": 99800,
                    "availability": "OutOfStock",
                    "on_sale": False,
                    "in_shop_all": False,
                },
                {
                    "slug": "phone-5",
                    "name": "Phone (5)",
                    "price_jpy": 129800,
                    "availability": "InStock",
                    "on_sale": False,
                    "in_shop_all": True,
                },
            ],
        }
        diff = sync_nothing.compute_diff(old, new)
        self.assertEqual([p["slug"] for p in diff["new_products"]], ["phone-5"])
        self.assertEqual(diff["new_support_models"], ["Nothing Phone (5)"])
        self.assertEqual(diff["removed_support_models"], ["Nothing Phone (2)"])
        self.assertTrue(any("shop-all" in line for line in diff["minor_changes"]))
        self.assertTrue(any("サポート掲載終了" in line for line in diff["minor_changes"]))


class TestNothingOsMainExtraction(unittest.TestCase):
    def test_header_footer_noise_does_not_change_hash(self) -> None:
        html_a = "<html><head><title>Nothing OS 5.0</title></head><body><header>Promo A</header><main><h1>Nothing OS 5.0</h1><p>Core feature</p></main><footer>Footer A</footer></body></html>"
        html_b = "<html><head><title>Nothing OS 5.0</title></head><body><header>Promo B Changed!</header><main><h1>Nothing OS 5.0</h1><p>Core feature</p></main><footer>Footer B Changed!</footer></body></html>"
        html_c = "<html><head><title>Nothing OS 5.1</title></head><body><header>Promo B</header><main><h1>Nothing OS 5.1</h1><p>New feature</p></main><footer>Footer B</footer></body></html>"

        a = sync_nothing.parse_nothing_os_from_html("https://jp.nothing.tech/nothing-os", 200, html_a)
        b = sync_nothing.parse_nothing_os_from_html("https://jp.nothing.tech/nothing-os", 200, html_b)
        c = sync_nothing.parse_nothing_os_from_html("https://jp.nothing.tech/nothing-os", 200, html_c)

        self.assertEqual(a["content_hash"], b["content_hash"])
        self.assertNotEqual(a["content_hash"], c["content_hash"])
        self.assertEqual(c["version_label"], "Nothing OS 5.1")


class TestAiValidationAndCmd(unittest.TestCase):
    def _sample_design_md(self) -> str:
        sections = "\n\n".join(f"## {i}. Section {i}\nBody content for section {i}." for i in range(1, 10))
        return (
            "---\nname: nothing-cmf-design-system\nversion: 2026.12.25\nbrand: Nothing\ntokens:\n  color: {}\n---\n\n"
            + sections
            + "\n\n<!-- AUTO-SYNC:START -->\n## 10. Live\n<!-- AUTO-SYNC:END -->\n"
        )

    def test_raw_decode_json_extraction(self) -> None:
        raw = 'Leading commentary {not json} then:\n```json\n{"updated_design_md": "ok", "pr_title": "t", "pr_body": "b"}\n```\nTrailing {extra}'
        obj = sync_nothing.extract_first_json_object(raw)
        self.assertEqual(obj["updated_design_md"], "ok")
        self.assertEqual(obj["pr_title"], "t")

    def test_validate_design_md_rules(self) -> None:
        valid_md = self._sample_design_md()
        ok, reason = sync_nothing.validate_design_md(valid_md, valid_md)
        self.assertTrue(ok, reason)

        # Missing section
        bad_sec = valid_md.replace("## 5. Section 5", "### 5. Broken")
        ok, reason = sync_nothing.validate_design_md(bad_sec, valid_md)
        self.assertFalse(ok)
        self.assertEqual(reason, "missing_section_5")

        # Tab in frontmatter
        bad_tab = valid_md.replace("  color: {}", "\tcolor: {}")
        ok, reason = sync_nothing.validate_design_md(bad_tab, valid_md)
        self.assertFalse(ok)
        self.assertEqual(reason, "frontmatter_contains_tabs")

        # Missing AUTO-SYNC marker
        bad_sync = valid_md.replace("<!-- AUTO-SYNC:END -->", "")
        ok, reason = sync_nothing.validate_design_md(bad_sync, valid_md)
        self.assertFalse(ok)
        self.assertEqual(reason, "auto_sync_markers_invalid_count")

    def test_hermes_cmd_flags_and_env_override(self) -> None:
        with mock.patch.dict(os.environ, {"NOTHING_SYNC_PROVIDER": "google-ai-ultra"}, clear=False):
            os.environ.pop("NOTHING_SYNC_MODEL", None)
            cmd = sync_nothing.build_hermes_chat_cmd("/tmp/q.txt")
        self.assertIn("--ignore-rules", cmd)
        self.assertIn("-t", cmd)
        self.assertEqual(cmd[cmd.index("-t") + 1], "")
        self.assertIn("--reasoning", cmd)
        self.assertEqual(cmd[cmd.index("--reasoning") + 1], "low")
        self.assertIn("--run-budget", cmd)
        self.assertEqual(cmd[cmd.index("--run-budget") + 1], "150")
        self.assertIn("--source", cmd)
        self.assertEqual(cmd[cmd.index("--source") + 1], "tool")
        self.assertNotIn("-m", cmd)

        with mock.patch.dict(os.environ, {"NOTHING_SYNC_MODEL": "custom-model"}, clear=False):
            cmd2 = sync_nothing.build_hermes_chat_cmd("/tmp/q.txt")
        self.assertIn("-m", cmd2)
        self.assertEqual(cmd2[cmd2.index("-m") + 1], "custom-model")


class TestCommitCatalogAndStatus(unittest.TestCase):
    def test_build_and_execute_git_commit_verbatim(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td)
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=repo, check=True)
            subprocess.run(["git", "config", "user.name", "Test Bot"], cwd=repo, check=True)
            (repo / "a.txt").write_text("hello\n", encoding="utf-8")
            subprocess.run(["git", "add", "a.txt"], cwd=repo, check=True)

            sync_nothing.git_commit_with_message("chore(sync): test", ["- #1 bullet", "- price change"], cwd=repo)
            log = subprocess.run(["git", "log", "-1", "--pretty=%B"], cwd=repo, capture_output=True, text=True, check=True).stdout
            self.assertIn("chore(sync): test", log)
            self.assertIn("- #1 bullet", log)

    def test_design_and_catalog_auto_sync_match(self) -> None:
        snapshot = {
            "synced_at_jst": "2026-12-25 18:00 JST",
            "counts": {"sitemap_products": 1, "shop_all_products": 1, "sale_products": 1, "support_guide_models": 32},
            "nothing_os": {"version_label": "Nothing OS 5.0", "content_hash": "abc"},
            "products": [
                {
                    "slug": "phone-3",
                    "name": "Phone (3)",
                    "url": "https://jp.nothing.tech/products/phone-3",
                    "price_jpy": 99800,
                    "availability": "InStock",
                    "in_shop_all": True,
                    "on_sale": True,
                }
            ],
        }
        design = "---\nversion: 2026.01.01\n---\n<!-- AUTO-SYNC:START -->\nold\n<!-- AUTO-SYNC:END -->\n"
        catalog = "# Catalog\n<!-- AUTO-SYNC:START -->\nold\n<!-- AUTO-SYNC:END -->\n"

        d_out = sync_nothing.update_auto_sync_block(design, snapshot)
        c_out = sync_nothing.update_catalog_auto_sync_block(catalog, snapshot)
        self.assertIn("¥99,800", d_out)
        self.assertIn("¥99,800", c_out)
        self.assertIn("InStock", d_out)
        self.assertIn("InStock", c_out)
        self.assertIn("version: 2026.12.25", d_out)

    def test_status_merge_and_atomic_write(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            st_path = Path(td) / "status.json"
            s1 = sync_nothing.save_status(
                {"last_run_jst": "2026-12-25 09:00 JST", "last_published_sha": "abc1234", "status": "ok", "action": "no_change"},
                path=st_path,
            )
            self.assertEqual(s1["last_ok_run_jst"], "2026-12-25 09:00 JST")
            self.assertEqual(s1["consecutive_errors"], 0)

            s2 = sync_nothing.save_status(
                {"last_run_jst": "2026-12-25 10:00 JST", "status": "partial", "action": "aborted", "error": "low coverage"},
                path=st_path,
            )
            self.assertEqual(s2["last_ok_run_jst"], "2026-12-25 09:00 JST")
            self.assertEqual(s2["last_published_sha"], "abc1234")
            self.assertEqual(s2["consecutive_errors"], 1)

    def test_sync_hermes_skill_places_references(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            fake_root = Path(td) / "repo"
            fake_skill = Path(td) / "skill"
            fake_root.mkdir()
            (fake_root / "SKILL.md").write_text("skill", encoding="utf-8")
            (fake_root / "DESIGN.md").write_text("design", encoding="utf-8")
            (fake_root / "CATALOG.md").write_text("catalog", encoding="utf-8")
            fake_skill.mkdir()
            (fake_skill / "DESIGN.md").write_text("stale", encoding="utf-8")

            with mock.patch.object(sync_nothing, "ROOT", fake_root), mock.patch.object(sync_nothing, "HERMES_SKILL_DIR", fake_skill):
                sync_nothing.sync_hermes_skill()

            self.assertTrue((fake_skill / "SKILL.md").is_file())
            self.assertTrue((fake_skill / "references" / "DESIGN.md").is_file())
            self.assertTrue((fake_skill / "references" / "CATALOG.md").is_file())
            self.assertFalse((fake_skill / "DESIGN.md").exists())


if __name__ == "__main__":
    unittest.main()
