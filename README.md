# nothing-design-md

An open-source, self-updating **Nothing & CMF by Nothing** design system (`DESIGN.md`), Agent Skill (`SKILL.md`), and Japan product encyclopedia (`CATALOG.md`) synced daily from [`https://jp.nothing.tech/`](https://jp.nothing.tech/) via **Hermes Agent** (using a Google AI Ultra subscription via OAuth — no separate Gemini API key required).

## Architecture & Maintenance Boundaries

| File | Role | Update Mode |
| :--- | :--- | :--- |
| [`DESIGN.md`](./DESIGN.md) | YAML design tokens (`observed` vs `derived` provenance) + 9 canonical design sections + live `AUTO-SYNC` table | Sections 1–9: curated (AI-proposed via PR on major changes); Section 10 (`AUTO-SYNC`): automated daily |
| [`CATALOG.md`](./CATALOG.md) | Live sitemap product index + detailed hardware specs, Glyph evolution, and archive | Section 2 (`AUTO-SYNC`): automated daily from same snapshot as `DESIGN.md`; Sections 1 & 3–9: manually curated |
| [`SKILL.md`](./SKILL.md) | Portable [Agent Skills](https://agentskills.io) definition (`license: MIT`, progressive disclosure) | Manually curated; deployed to Hermes with `references/DESIGN.md` & `references/CATALOG.md` |
| [`data/nothing_jp_snapshot.json`](./data/nothing_jp_snapshot.json) | Normalized daily snapshot (JSON-LD `@graph` products, collections, support models, `/nothing-os` `<main>` hash) | Automated daily |
| [`scripts/sync_nothing.py`](./scripts/sync_nothing.py) | Stdlib-only Python 3 crawler, fail-closed quality gate, diff engine, idempotent PR automation | Source of truth |

## Daily Automation Flow

1. **Crawl with Retry & Fail-Closed Quality Gate**:
   - Fetches `jp.nothing.tech` (`sitemap.xml`, all product JSON-LD `@graph` nodes, `shop-all`, `sale`, `/pages/support-product-help` with HTML entity/NBSP normalization, and `/nothing-os` `<main>` content) with exponential backoff retry (up to 3 retries on 5xx/429/timeout, respecting `Retry-After`) and response size caps.
   - If required pages fail, HTTP/price/availability coverage drops below `80%`, or product/support counts drop by more than `50%`, the sync **fails closed** (`status: "partial"` or `"failed"`, `action: "aborted"`) without overwriting snapshots, docs, git, or local Hermes skills.
2. **No changes**: Syncs confirmed `main` files to Hermes skill and reports coverage + heartbeat.
3. **Minor changes** (price / stock / sale / `shop-all` membership / removed product or support model): Deterministically updates `DESIGN.md` & `CATALOG.md` `AUTO-SYNC` blocks + snapshot JSON, commits & pushes to `main`, and syncs the Hermes skill.
4. **Major changes** (new product / new support model / `/nothing-os` `<main>` update):
   - Uses a single fixed PR branch (`auto/nothing-design-sync`). If an open PR already covers the same snapshot, skips duplicate PR creation and LLM execution (`action: "pr_pending"`).
   - Otherwise invokes isolated `hermes chat --oneshot --ignore-rules -t "" --reasoning low --run-budget 150 --source tool` (using `NOTHING_SYNC_PROVIDER`, default `google-ai-ultra`, and optional `NOTHING_SYNC_MODEL`), validates YAML frontmatter + sections 1–9 + `AUTO-SYNC` markers, and creates/updates the PR.
   - Local Hermes skills are **never** overwritten by unmerged PR proposals—only confirmed `main` commits are deployed.

## Using with AI Agents

### Always-Latest Raw URLs
- `https://raw.githubusercontent.com/kamihicouki/nothing-design-md/main/DESIGN.md`
- `https://raw.githubusercontent.com/kamihicouki/nothing-design-md/main/SKILL.md`
- `https://raw.githubusercontent.com/kamihicouki/nothing-design-md/main/CATALOG.md`

### Claude Code
Copy `DESIGN.md` and `CATALOG.md` into your project (or reference them) and add to `CLAUDE.md`:
```markdown
When generating or reviewing Nothing / CMF UIs, follow `DESIGN.md` tokens and ground product specs in `CATALOG.md`.
```

### Cursor
Create `.cursor/rules/nothing-design.mdc` referencing `@DESIGN.md` and `@CATALOG.md`, or install this repository as a skill directory.

### OpenAI Codex
Reference `DESIGN.md` / `CATALOG.md` in `AGENTS.md`, or place `SKILL.md` plus `references/DESIGN.md` and `references/CATALOG.md` in your skills directory.

### Hermes Agent
`scripts/sync_nothing.py` automatically deploys confirmed `main` files into `$HERMES_HOME/skills/creative/nothing-design-system/` (`SKILL.md`, `references/DESIGN.md`, `references/CATALOG.md`), allowing progressive loading via `skill_view`.

## CLI Usage & Environment Variables

```bash
# Side-effect-free check (fetch + quality gate + diff preview only)
python3 scripts/sync_nothing.py --dry-run

# Local file update only (no git commit/push/PR)
python3 scripts/sync_nothing.py --no-git

# Run unit tests (stdlib unittest, zero external deps)
python3 -m unittest discover -s tests -v
```

| Environment Variable | Default | Purpose |
| :--- | :--- | :--- |
| `NOTHING_SYNC_PROVIDER` | `google-ai-ultra` | Hermes inference provider for major-change `DESIGN.md` PR proposals |
| `NOTHING_SYNC_MODEL` | *(unset: follows `config.yaml`)* | Optional model override passed to `hermes chat -m` |
| `HERMES_HOME` | `~/.hermes` | Base directory for Hermes state JSON, lock file, and skill sync |
| `HERMES_BIN` | `~/.local/bin/hermes` | Path to Hermes CLI executable |
| `NOTHING_DESIGN_REPO` | `~/git/nothing-design-md` | Repository path override used by the Hermes cron wrapper script |

## Disclaimer

This is an unofficial, community-maintained open-source design reference extracted from publicly accessible pages on `jp.nothing.tech`. Nothing, CMF by Nothing, Glyph, and related trademarks belong to Nothing Technology Limited.
