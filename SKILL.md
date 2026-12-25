---
name: nothing-design-system
description: Use when designing or reviewing Nothing / CMF by Nothing UIs, hardware pages, or product cards. Applies official tokens and verified catalog specs.
license: MIT
---

# Nothing & CMF Design System Skill

Use this skill whenever building, styling, reviewing, or prototyping UIs, web pages, dashboards, mobile views, or product documentation inspired by **Nothing** or **CMF by Nothing**.

## Progressive Disclosure (Read Only What You Need)

1. **Always start with `references/DESIGN.md`** (or repository root `DESIGN.md` when working directly inside the repo):
   - YAML design tokens (`observed` web CSS values vs `derived` hardware/OS values), semantic action/status/focus/motion tokens, typography rules, component specs, and the live `AUTO-SYNC` lineup snapshot.
2. **Load `references/CATALOG.md`** (or repository root `CATALOG.md`) **only when product specs are needed**:
   - Auto-synced live sitemap index plus curated hardware dimensions, weights, Glyph LED specifications, audio drivers, and Japan FeliCa/eSIM details.

## Execution Workflow

1. **Choose the Brand Mode**:
   - **Nothing Mainline (Default)**: Monochrome `#FFFFFF` / `#040404` / `#000000` canvas, `#F4F4F4` / `#181818` flat islands with `1px` hairline borders (`#D8D9D9` / `#2A2A2A`), `NType 82` / `Geist` + `LatteraMonoLL` / `Geist Mono` + sparing `Ndot` display accents, single `#C8102E` / `#D71921` red status dot.
   - **CMF by Nothing Mode**: Matte tactile cards, modular hardware controls (Smart Dial / Energy Slider / swappable panel motifs), `#FF4F00` CMF Orange primary accent **paired with `#040404` dark ink** for WCAG AA contrast.
2. **Apply Structural, Accessibility & Typographic Gates**:
   - Zero multi-layer drop shadows; use `1px` hairline borders or flat surface shifts.
   - Enable `font-variant-numeric: tabular-nums` on all prices, specs, timers, and comparison matrices.
   - Keep official product naming verbatim with parentheses (e.g., `Phone (4a) Pro`, `Headphone (1) Pro`, `Ear (3)`).
   - Preserve visible `2px` focus rings (`:focus-visible`) and honor `prefers-reduced-motion: reduce`.
3. **Ground All Product Data**:
   - Never fabricate JPY prices, LED counts, battery capacities, driver sizes, or FeliCa/eSIM support—pull strictly from `CATALOG.md` or the `<!-- AUTO-SYNC -->` table in `DESIGN.md`.
   - If a requested spec is marked `公式未公表`, preserve that honestly rather than guessing.
4. **Quality Audit Before Output**:
   - Verify WCAG AA contrast (`>= 4.5:1` for body/button text; never place white small text on `#FF4F00`).
   - Verify no unrequested SaaS gradients or decorative shadows leaked into styles.
   - Verify dot-matrix fonts are never applied to body paragraphs.

## Local Hermes Automation Note (Optional)

When running inside a Hermes Agent environment configured with the daily sync cron job, check the machine-readable sync status at `$HERMES_HOME/state/nothing-design-sync-status.json` (default `~/.hermes/state/nothing-design-sync-status.json`) for the latest run timestamp, HTTP/price/availability coverage, detected diff, and commit/PR URL.
