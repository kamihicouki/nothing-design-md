---
name: nothing-design-system
description: Apply Nothing Technology and CMF by Nothing's official visual design system, hardware-inspired UI tokens, and verified jp.nothing.tech product catalog when designing UIs, landing pages, product cards, dashboards, or hardware/software specs. Also supports checking the daily Hermes auto-sync status.
---

# Nothing & CMF Design System Skill

Use this skill whenever the user asks to design, build, review, or prototype UIs, web pages, dashboards, mobile screens, or product documentation inspired by **Nothing** or **CMF by Nothing**, or asks about the daily Nothing catalog/design sync status.

## Required Context Files

Before generating code or copy, read these companion files from this skill directory (synced automatically from `/home/ubuntu/git/nothing-design-md/`):
1. **`DESIGN.md`** — Canonical visual tokens (YAML frontmatter), color roles, Geist/Ndot/Mono typography rules, component stylings, layout principles, Do's/Don'ts, and the auto-synced lineup snapshot.
2. **`CATALOG.md`** — Exhaustive 64-product encyclopedia (all 30 `jp.nothing.tech` sitemap products + 34 support/OS/archive items) with verified JPY prices, dimensions, weights, Glyph specs, audio drivers, and FeliCa/eSIM support.

## Checking Daily Sync Status (Telegram / CLI)

When the user asks about the status of the Nothing daily sync job (e.g. "Nothing同期の状況は？", "nothing-design-sync status"):
- Read `/home/ubuntu/.hermes/state/nothing-design-sync-status.json` for the latest execution timestamp, result, product/OS counts, diff summary, and commit/PR URL.
- Optionally check `hermes cron runs` for the job `Nothing Design & Catalog 日次同期`.

## Execution Workflow

1. **Choose the Brand Mode**:
   - **Nothing Mainline (Default)**: Monochrome `#FFFFFF` / `#000000` canvas, `#F5F5F5` / `#141414` flat islands with `1px` hairline borders, `Geist` + `Geist Mono` + subtle dot-matrix display accents, single `#D71921` red status dot.
   - **CMF by Nothing Mode**: Matte tactile cards, modular hardware controls (Smart Dial / Energy Slider / swappable panel motifs), `#FF4F00` CMF Orange primary accent.
2. **Apply Structural & Typographic Gates**:
   - Zero multi-layer drop shadows; use `1px` hairline borders or flat surface shifts (`#F5F5F5` / `#141414`).
   - Enable `tabular-nums` on all prices, specs, timers, and comparison matrices.
   - Keep official product naming verbatim with parentheses (e.g., `Phone (4a) Pro`, `Headphone (1) Pro`, `Ear (3)`).
3. **Ground All Product Data**:
   - Never fabricate JPY prices, LED counts, battery mAh, driver sizes, or FeliCa support—pull strictly from `CATALOG.md` or the `<!-- AUTO-SYNC -->` snapshot in `DESIGN.md`.
   - If a requested spec is marked `公式未公表`, preserve that honestly rather than guessing.
4. **Quality Audit Before Output**:
   - Check WCAG contrast (`>= 4.5:1` for body text).
   - Verify no unrequested purple/blue SaaS gradients or decorative shadows leaked into the CSS.
   - Verify dot-matrix fonts are never applied to body paragraphs.
