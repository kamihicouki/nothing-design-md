# nothing-design-md

An open-source, self-updating **Nothing & CMF by Nothing** design system (`DESIGN.md`), AI agent skill (`SKILL.md`), and exhaustive Japan product encyclopedia (`CATALOG.md`) synced daily from [`https://jp.nothing.tech/`](https://jp.nothing.tech/) via **Hermes Agent** (using Google AI Ultra OAuth — zero Gemini API billing).

## Architecture (3-Layer AI Agent Specification)

| File | Standard | Purpose |
| :--- | :--- | :--- |
| [`DESIGN.md`](./DESIGN.md) | Google Stitch / `design.md` | Machine-readable YAML design tokens + 9 canonical visual design sections + auto-synced live lineup snapshot for AI coding agents. |
| [`SKILL.md`](./SKILL.md) | Agent Skills (`agentskills.io`) | Reusable agent skill instructions for Claude Code, Cursor, OpenAI Codex, Gemini, and Hermes Agent. |
| [`CATALOG.md`](./CATALOG.md) | Encyclopedia Database | Complete 64-product database (30 active/sitemap SKUs + 34 official support, OS 5.0, and legacy archive products). |
| [`scripts/sync_nothing.py`](./scripts/sync_nothing.py) | Python 3 (stdlib only) | Daily crawler that fetches `jp.nothing.tech` sitemaps, collections, `/nothing-os`, and support guides, diffs changes, invokes `hermes chat` (Google AI Ultra OAuth) on major changes, auto-creates GitHub PRs, syncs the local Hermes skill, and reports daily status to Telegram. |

## Daily Automation Flow (Hermes Agent Cron — 09:00 JST)

1. **Crawl & Diff**: Fetches `jp.nothing.tech` (`sitemap.xml`, `shop-all`, `sale`, `/nothing-os`, `/pages/support-product-help`) and compares against `data/nothing_jp_snapshot.json`.
2. **No changes**: Records status JSON and sends a concise daily heartbeat to Telegram (zero LLM tokens used).
3. **Minor changes (price / sale / stock)**: Deterministically updates the `AUTO-SYNC` table in `DESIGN.md` + snapshot JSON, commits & pushes to `main`, syncs the local Hermes skill, and reports to Telegram.
4. **Major changes (new product / upcoming support model / Nothing OS update)**: Invokes `hermes chat --oneshot --provider google-ai-ultra` to enrich `DESIGN.md`'s tokens & prose, validates structural integrity, opens a reviewable GitHub Pull Request (`gh pr create`), and reports the PR URL + diff to Telegram.

## Using with AI Agents

### Always-Latest URL (Raw GitHub)
- `https://raw.githubusercontent.com/kamihicouki/nothing-design-md/main/DESIGN.md`
- `https://raw.githubusercontent.com/kamihicouki/nothing-design-md/main/SKILL.md`
- `https://raw.githubusercontent.com/kamihicouki/nothing-design-md/main/CATALOG.md`

### Claude Code / Cursor / Codex / Hermes
Reference `DESIGN.md` in `CLAUDE.md`, `.cursor/rules/`, or install this folder as an Agent Skill (`SKILL.md` + `DESIGN.md` + `CATALOG.md`).

## Disclaimer

This is an unofficial, community-maintained open-source design reference extracted from publicly accessible pages on `jp.nothing.tech`. Nothing, CMF by Nothing, Glyph, and related trademarks belong to Nothing Technology Limited.
