---
name: nothing-cmf-design-system
version: 2026.12.31
brand: Nothing Technology / CMF by Nothing
source: https://jp.nothing.tech/
license: MIT
spec: nothing-design-md/v1
spec_note: "Custom YAML token schema inspired by Google Stitch DESIGN.md conventions; separates jp.nothing.tech CSS observed values from hardware/OS derived values."
tokens:
  provenance:
    observed: "Measured directly from live jp.nothing.tech production CSS & storefront DOM"
    derived: "Derived from Nothing/CMF hardware finishes, Nothing OS 5.0 system UI, and WCAG-verified UI extensions"
  color:
    observed_web:
      brand_red: "#C8102E"
      brand_blue: "#002F6C"
      brand_yellow: "#FFC700"
      ink_black: "#040404"
      surface_dark: "#181818"
      surface_subtle_light: "#F4F4F4"
      border_hairline: "#D8D9D9"
    surface:
      canvas_light: "#FFFFFF"          # derived (pure storefront background)
      canvas_subtle: "#F4F4F4"         # observed (jp.nothing.tech CSS)
      canvas_dark: "#000000"           # derived (OLED Nothing OS canvas)
      surface_elevated_dark: "#181818" # observed (jp.nothing.tech CSS)
      surface_glass: "rgba(255, 255, 255, 0.72)"  # derived
      surface_glass_dark: "rgba(24, 24, 24, 0.78)" # derived
    ink:
      primary_light: "#040404"         # observed (jp.nothing.tech CSS)
      secondary_light: "#595959"       # derived (WCAG AA >= 7:1 on #FFFFFF)
      primary_dark: "#F4F4F4"          # observed
      secondary_dark: "#A3A3A3"        # derived (WCAG AA >= 7:1 on #000000)
    border:
      hairline_light: "#D8D9D9"        # observed (jp.nothing.tech CSS)
      hairline_dark: "#2A2A2A"         # derived
      dotted_matrix: "#BDBDBD"         # derived
    accent:
      nothing_red_web: "#C8102E"       # observed (jp.nothing.tech CSS)
      nothing_red_led: "#D71921"       # derived (hardware LED / record dot)
      nothing_blue_web: "#002F6C"      # observed (jp.nothing.tech CSS)
      nothing_yellow_web: "#FFC700"    # observed (jp.nothing.tech CSS)
      glyph_white: "#FFFFFF"           # derived
      cmf_orange: "#FF4F00"            # derived (CMF hardware signature; pair with #040404 ink for WCAG AA)
      cmf_turquoise: "#00A6A6"         # derived
      cmf_light_green: "#A8D5BA"       # derived
      cmf_coral: "#FF6B5B"             # derived
      nothing_pink: "#F2A7C6"          # derived
    action:
      primary_bg_light: "#040404"
      primary_fg_light: "#FFFFFF"
      primary_bg_dark: "#F4F4F4"
      primary_fg_dark: "#040404"
      cmf_bg: "#FF4F00"
      cmf_fg: "#040404"                # ~6.0:1 contrast ratio on #FF4F00 (WCAG AA compliant; avoid #FFFFFF for small text)
      destructive_bg: "#C8102E"
      destructive_fg: "#FFFFFF"
      disabled_bg_light: "#E6E6E6"
      disabled_fg_light: "#6E6E6E"
      disabled_bg_dark: "#242424"
      disabled_fg_dark: "#8A8A8A"
    status:
      success_light: "#146C43"
      success_dark: "#4ADE80"
      warning_light: "#8A5A00"
      warning_dark: "#FFC700"
      error_light: "#C8102E"
      error_dark: "#FF5C72"
      info_light: "#002F6C"
      info_dark: "#7CB0FF"
  focus_ring:
    color_light: "#040404"
    color_dark: "#F4F4F4"
    color_cmf: "#040404"
    width: "2px"
    offset: "2px"
    style: "solid"
  typography:
    observed_web_families:
      display_dot: "'Ndot', 'Ndot 55', 'DotGothic16', monospace"
      brand_sans: "'NType 82', 'Geist', 'Inter', 'Noto Sans JP', -apple-system, sans-serif"
      brand_mono: "'LatteraMonoLL', 'Geist Mono', 'JetBrains Mono', monospace"
    display_dot: "'Ndot', 'Ndot 55', 'DotGothic16', 'Space Mono', monospace"
    ui_sans: "'NType 82', 'Geist', 'Inter', 'Noto Sans JP', -apple-system, sans-serif"
    mono_tech: "'LatteraMonoLL', 'Geist Mono', 'JetBrains Mono', 'Space Mono', monospace"
    scale:
      hero: "clamp(2.5rem, 6vw, 4.5rem)"
      h1: "2.25rem"
      h2: "1.5rem"
      h3: "1.125rem"
      body: "0.9375rem"
      label_micro: "0.75rem"
  radius:
    sharp: "0px"
    card_hardware: "16px"
    card_os: "24px"
    pill: "9999px"
  spacing:
    unit: "4px"
    grid_gutter: "16px"
    section_gap: "64px"
  motion:
    duration_fast: "120ms"
    duration_base: "180ms"
    duration_slow: "280ms"
    easing_mechanical: "cubic-bezier(0.2, 0.8, 0.2, 1)"
    reduced_motion: "Honor prefers-reduced-motion: reduce by disabling transforms/pulses and using <=50ms opacity transitions"
---

# DESIGN.md — Nothing & CMF by Nothing Design System

AI coding agents, UI generators (Claude Code, Cursor, OpenAI Codex, Gemini, Google Stitch, Hermes Agent), and designers should treat this document as the canonical visual and industrial design specification for **Nothing** and **CMF by Nothing**.

* **Specification Format**: Inspired by Google Stitch `DESIGN.md` conventions, extended with a machine-readable YAML token header (`spec: nothing-design-md/v1`).
* **Token Provenance Policy**: Every color and typography token explicitly distinguishes between **`observed`** values measured from live `jp.nothing.tech` production CSS and **`derived`** values extrapolated from Nothing/CMF hardware finishes, Nothing OS 5.0 system UI, and WCAG AA/AAA accessibility requirements.
* Companion product encyclopedia: [`CATALOG.md`](./CATALOG.md).
* Companion agent workflow skill: [`SKILL.md`](./SKILL.md).

## 1. Visual Theme & Atmosphere

Nothing's design language is **Industrial Brutalist Minimalism meets Hardware Transparency**—inspired by 1970s laboratory/factory-floor instruments (Dieter Rams' functionalism, IBM factory uniforms, Teenage Engineering's tactile controls, and Massimo Vignelli's subway-map modularity).

* **Core Mood (Nothing Mainline)**: Stark, honest, monochrome-first (`#FFFFFF` / `#040404` / `#000000`), high-contrast, utilitarian yet playful. Every visual element should look like it has a physical mechanical purpose—no decorative gradients, no glossy drop shadows, no generic SaaS fluff.
* **Core Mood (CMF by Nothing Sub-brand)**: Approachable industrial modularity. Matte tactile surfaces punctuated by high-chroma **CMF Orange (`#FF4F00`)**, **Turquoise**, **Light Green**, and **Coral**, emphasizing physical dials, sliders, and swappable parts.
* **Software Philosophy (Nothing OS 5.0 / Android 17)**: Wallpaper-aware calm surfaces, **Geist** system typography, hardware-blueprint **Micrographics** and bold **Gooey** clock faces, transparent widgets, and distraction-free **Glyph** / **Away Time** / **Essential AI** minimalism.

## 2. Color Palette & Roles

### 2.1 Core Surfaces, Ink & Accents (with Provenance)

| Role | Token | Hex / Value | Provenance | Usage Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Light Canvas** | `canvas_light` | `#FFFFFF` | `derived` | Primary light-mode background (`jp.nothing.tech` storefront, spec sheets). |
| **Subtle Surface** | `canvas_subtle` | `#F4F4F4` | `observed` | Product cards, spec table alternate rows, recessed technical panels. |
| **Dark Canvas** | `canvas_dark` | `#000000` | `derived` | Primary dark-mode / Nothing OS OLED background. Pure `#000000`, never muddy navy. |
| **Dark Elevated** | `surface_elevated_dark` | `#181818` | `observed` | Dark-mode cards, modals, and hardware widget tiles. |
| **Primary Ink** | `primary_light` / `primary_dark` | `#040404` / `#F4F4F4` | `observed` | High-contrast headings and body copy (WCAG AAA target). |
| **Secondary Ink** | `secondary_light` / `secondary_dark` | `#595959` / `#A3A3A3` | `derived` | Technical metadata, SKU codes, footnotes, captions (`>= 7:1` on primary canvases). |
| **Hairline Border** | `hairline_light` / `hairline_dark` | `#D8D9D9` / `#2A2A2A` | `observed` / `derived` | 1px structural dividers separating modular "islands" (subway-map grid). |
| **Nothing Red (Web / LED)** | `nothing_red_web` / `nothing_red_led` | `#C8102E` / `#D71921` | `observed` / `derived` | **Strict micro-accent only**: recording indicator dots, right-channel `(R)` marker, live status pulse, destructive action badges. Never use as a full-screen background. |
| **Brand Blue / Yellow (Web)** | `nothing_blue_web` / `nothing_yellow_web` | `#002F6C` / `#FFC700` | `observed` | Storefront editorial accents and `(a)` series colorways paired with monochrome chrome. |
| **CMF Orange** | `cmf_orange` | `#FF4F00` | `derived` | CMF sub-brand signature accent for dials, sliders, badges, and CMF CTAs. **Always pair with `#040404` dark ink** (~6.0:1 contrast, WCAG AA compliant; white `#FFFFFF` on `#FF4F00` is ~3.4:1 and fails AA for normal text). |

### 2.2 Semantic Action, Status & Focus Tokens

| Category | Token | Light Mode | Dark Mode | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Action** | `action.primary_bg` / `fg` | `#040404` / `#FFFFFF` | `#F4F4F4` / `#040404` | High-contrast monochrome pill CTA. |
| **CMF Action** | `action.cmf_bg` / `fg` | `#FF4F00` / `#040404` | `#FF4F00` / `#040404` | Dark ink `#040404` mandatory for WCAG AA legibility. |
| **Destructive** | `action.destructive_bg` / `fg` | `#C8102E` / `#FFFFFF` | `#C8102E` / `#FFFFFF` | Confirmations, delete, stop recording. |
| **Status: Success** | `status.success` | `#146C43` | `#4ADE80` | `InStock` badges, verified sync states. |
| **Status: Warning** | `status.warning` | `#8A5A00` | `#FFC700` | `LimitedAvailability`, `PreOrder`, `partial` sync alerts. |
| **Status: Error** | `status.error` | `#C8102E` | `#FF5C72` | `OutOfStock` error states, validation errors, `failed` sync. |
| **Status: Info** | `status.info` | `#002F6C` | `#7CB0FF` | Neutral technical advisories and OS release notes. |
| **Focus Ring** | `focus_ring` | `2px solid #040404` (`offset: 2px`) | `2px solid #F4F4F4` (`offset: 2px`) | Never remove `:focus-visible`; on `#FF4F00` surfaces use `#040404` ring. |

## 3. Typography Rules

Nothing pairs **industrial dot-matrix display accents** with **clean Neo-Grotesque UI sans** and **tabular monospace technical labels**. Production web CSS on `jp.nothing.tech` loads `NType 82`, `LatteraMonoLL`, and `Ndot` (`observed`); when proprietary web fonts are unavailable in open-source projects, fall back cleanly to `Geist` / `Inter` / `Noto Sans JP` and `Geist Mono` / `JetBrains Mono` (`derived`).

1. **Display / Hardware Accent (`display_dot`)**: `'Ndot', 'Ndot 55', 'DotGothic16', 'Space Mono', monospace`
   * Use for hero numerals, model identifiers (`Phone (4a) Pro`, `Headphone (1) Pro`), status counters, and Glyph Matrix / Micrographics readouts.
   * **Never** use dot-matrix fonts for multi-line body paragraphs or dense tables.
2. **Primary UI & Body (`ui_sans`)**: `'NType 82', 'Geist', 'Inter', 'Noto Sans JP', -apple-system, sans-serif`
   * `NType 82` (`observed` web) and `Geist` (`derived` Nothing OS 5.0) for settings, cards, navigation, and Japanese/English body copy.
   * Line-height: `1.5`–`1.65` for prose, `1.15` for headlines; tight tracking (`-0.02em`) on headings.
3. **Technical Metadata (`mono_tech`)**: `'LatteraMonoLL', 'Geist Mono', 'JetBrains Mono', 'Space Mono', monospace`
   * Use uppercase (`letter-spacing: 0.08em`, `0.75rem`) for hardware specs (`5080 MAH`, `IP68`, `LDAC`, `BT 6.1`, `137 MINI-LED`), prices (`¥79,800`), and grid coordinates.
   * Always enable `font-variant-numeric: tabular-nums` for prices, timers, and spec tables.

## 4. Component Stylings

### Buttons & CTAs
* **Primary CTA**: High-contrast pill (`border-radius: 9999px`) — solid `#040404` with `#FFFFFF` text on light canvas (inverted `#F4F4F4` / `#040404` on dark canvas). Zero box-shadow; hover shifts opacity or swaps border/fill cleanly.
* **CMF Primary CTA**: Solid `#FF4F00` pill with **`#040404` dark ink** (never white text for standard button sizes) and `2px solid #040404` `:focus-visible` outline.
* **Secondary / Spec CTA**: `1px` solid hairline outline pill (`transparent` fill, `#040404` / `#F4F4F4` border & text), uppercase monospace label.
* **Destructive / Record Action**: Circular or pill control with a `6px`–`8px` solid **`#C8102E` / `#D71921` red dot** indicator (referencing `Ear (3)` `TALK` and `Ear (note)` `RECORD` hardware buttons).

### Cards & Modular Islands
* **Storefront / Spec Cards**: Flat `#F4F4F4` (light) or `#181818` (dark) surface, `1px` hairline border (`#D8D9D9` / `#2A2A2A`), `16px` radius (or `0px` sharp technical grid cells for comparison matrices). Zero blur shadows.
* **OS / Glass Widgets**: `24px` corner radius, subtle `backdrop-filter: blur(12px)` over monochrome dot-grid or wallpaper-aware tint, mimicking transparent polycarbonate over internal circuitry.

### Forms, Validation & States
* **Inputs & Selects**: Flat `#FFFFFF` (light) or `#000000` (dark) fill with `1px solid` hairline border (`#D8D9D9` / `#2A2A2A`), `8px` or `0px` sharp radius, `min-height: 44px`, uppercase `0.75rem` monospace label above the field.
* **Focus & Error States**: Focus applies `2px solid` `focus_ring` with `2px` offset; invalid fields switch border to `status.error` (`#C8102E` / `#FF5C72`) and render a concise monospace helper message beneath the input—never rely on color alone (prefix with `[ERROR]` or an icon).
* **Disabled State**: Flat `action.disabled_bg` / `action.disabled_fg`, `cursor: not-allowed`, zero opacity-blur haze.

### Loading, Empty & Reduced-Motion States
* **Loading State**: Prefer a monochrome **Glyph Dot Matrix loader** (`3x3` or linear segmented dots stepping deterministically) or flat `#E6E6E6` / `#242424` wireframe skeletons with `1px` hairline outlines—no rainbow shimmers.
* **Empty State**: Centered modular island with a minimal dotted wireframe icon, short monospace status code (e.g. `NO_RESULTS_FOUND`), one-line plain explanation, and at most one pill reset CTA.
* **Reduced Motion (`prefers-reduced-motion: reduce`)**: Disable pulsing Glyph dots, rotary dial inertia, and slide transforms; replace with instant state swaps or `<= 50ms` opacity fades.

### Hardware-Inspired Tactile Controls
* **Roller / Dial Indicators**: Circular rotary sliders or stepped tick-mark tracks inspired by `Headphone (1) Pro` Roller and `CMF Buds Pro 2` / `CMF Clip Pro` Smart Dial.
* **Energy Slider / Flat EQ Toggle**: Crisp segmented mechanical toggle switches with distinct active/inactive detents rather than soft generic checkboxes.
* **Glyph Status Bar / Matrix**: Dot-grid progress indicators (`3x3` to `16x16` dot arrays or segmented linear LED bars) using pure white (`#FFFFFF`) on `#000000` to communicate timers, sync progress, or live states.

## 5. Layout Principles

* **Subway-Map Modular Grid**: Organize interfaces into crisp, visible geometric "islands" separated by `1px` borders or consistent `16px` gutters (`4px` base spacing unit).
* **Generous Architectural Whitespace**: Product photography and hero typography sit on wide, uncluttered canvases (`64px`–`96px` vertical section spacing) so hardware silhouettes carry the visual weight.
* **Asymmetric Precision**: Pair a bold left-aligned display title or oversized product shot with a tightly structured right-aligned monospace specification block.
* **Zero Visual Clutter**: Maximum 1 primary focal element per viewport band; hide secondary controls behind clean drawers or toggles.

## 6. Depth & Elevation

Nothing rejects traditional Material/iOS multi-layer drop shadows in favor of **flat physical layering**:

1. **Level 0 (Canvas)**: `#FFFFFF` (light) or `#000000` (dark).
2. **Level 1 (Recessed / Island)**: `#F4F4F4` (light) or `#181818` (dark) separated by a `1px` hairline border (`#D8D9D9` / `#2A2A2A`)—never `box-shadow`.
3. **Level 2 (Translucent Overlay / Glass)**: `rgba(255,255,255,0.72)` or `rgba(24,24,24,0.78)` with `backdrop-filter: blur(12px)` and `1px` crisp inner border, evoking transparent acrylic/glass over PCB layers.
4. **Level 3 (Active Signal)**: Pure white Glyph LED glow or `#C8102E` / `#D71921` red status dot.

## 7. Do's and Don'ts

### Do's
* **Do** anchor every UI in `#FFFFFF`/`#040404`/`#000000`/`#F4F4F4`/`#181818` monochrome first, then add at most one accent (`#C8102E` / `#D71921` for Nothing, `#FF4F00` with `#040404` ink for CMF).
* **Do** use parentheses in official Nothing product names exactly as styled: `Phone (4a) Pro`, `Headphone (1) Pro`, `Ear (3)`, `Ear (open)`.
* **Do** use tabular monospace (`LatteraMonoLL` / `Geist Mono` / `JetBrains Mono`) for numbers, specs, prices, and timestamps.
* **Do** make interactive states feel mechanical and instantaneous (`120ms`–`180ms` `cubic-bezier(0.2, 0.8, 0.2, 1)`), while honoring `prefers-reduced-motion: reduce`.
* **Do** honor WCAG AA/AAA contrast (`>= 4.5:1` for body and button labels, `>= 7:1` for primary monochrome ink) and preserve visible `2px` focus rings.

### Don'ts
* **Don't** use white text (`#FFFFFF`) on CMF Orange (`#FF4F00`) for body copy or standard buttons—use `#040404` ink instead.
* **Don't** use neon rainbow gradients, glassmorphic purple/blue "AI SaaS" glows, or heavy blurred drop shadows.
* **Don't** overuse Nothing Red (`#C8102E` / `#D71921`)—it is a precision hardware dot/signal, not a marketing banner background.
* **Don't** set long paragraphs in dot-matrix fonts; reserve dot-matrix strictly for short display labels, headings, and numeric counters.
* **Don't** invent product specs, colors, or prices; always ground product UIs in [`CATALOG.md`](./CATALOG.md) or the auto-synced inventory below.

## 8. Responsive Behavior

* **Desktop (`>= 1024px`)**: 12-column exposed-grid layout; 3–4 column product cards; side-by-side hero photography + monospace spec rail.
* **Tablet (`768px–1023px`)**: 2-column modular card grid; sticky horizontal category filter bar (`すべて / オーディオ / スマートフォン / ウォッチ / CMF / アクセサリー`).
* **Mobile (`< 768px`)**: Single-column stacked islands with `16px` horizontal padding, full-width pill CTAs (`min-height: 48px`), and horizontally scrollable comparison tables with pinned first column.

## 9. Agent Prompt Guide

When instructing an AI coding agent to build a Nothing-styled interface, reference this file directly:

* **Claude Code (`CLAUDE.md`)**: Add `UIやコンポーネントを生成する際は必ず DESIGN.md のトークンとルールに従い、製品情報は CATALOG.md を参照すること。`
* **Cursor (`.cursor/rules/nothing-design.mdc`)**: Reference `@DESIGN.md` and `@CATALOG.md`.
* **Prompt Pattern**:
  > *"Using `DESIGN.md` (Nothing mainline dark mode or CMF light mode with `#040404` text on `#FF4F00`), build a product comparison card for `Phone (4a) Pro` and `Phone (3)` using exact specs from `CATALOG.md`. Use `NType 82` / `Geist` + `Geist Mono`, 1px hairline borders (`#D8D9D9` / `#2A2A2A`), zero drop shadows, `prefers-reduced-motion` support, and a single `#C8102E` live-status dot."*

---

<!-- AUTO-SYNC:START -->
## 10. Live Synced Brand & Lineup Snapshot (`jp.nothing.tech`)

* **Last Verified Sync (JST)**: `2026-12-31 09:01 JST`
* **Active Sitemap Products**: **30** (`shop-all`: 27, `sale`: 9)
* **Official Support Guide Models**: **32**
* **Current OS Page**: `Nothing OS 5.0`

| Product | Brand | Price (JPY) | Status | Store | Sale | URL |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| `CMF Buds 2` | CMF by Nothing | ¥7,800 | OutOfStock | shop-all | - | [cmf-buds-2](https://jp.nothing.tech/products/cmf-buds-2) |
| `CMF Buds 2a` | CMF by Nothing | ¥6,000 | OutOfStock | shop-all | - | [cmf-buds-2a](https://jp.nothing.tech/products/cmf-buds-2a) |
| `CMF Buds Pro 2` | CMF by Nothing | ¥7,800 | InStock | shop-all | Sale | [cmf-buds-pro-2](https://jp.nothing.tech/products/cmf-buds-pro-2) |
| `CMF Clip Pro` | CMF by Nothing | ¥12,800 | InStock | shop-all | - | [cmf-clip-pro](https://jp.nothing.tech/products/cmf-clip-pro) |
| `CMF Headphone Pro` | CMF by Nothing | ¥15,800 | InStock | shop-all | - | [cmf-headphone-pro](https://jp.nothing.tech/products/cmf-headphone-pro) |
| `CMF Headphone Pro Ear Cushions` | CMF by Nothing | ¥3,580 | InStock | shop-all | - | [cmf-headphone-pro-ear-cushions](https://jp.nothing.tech/products/cmf-headphone-pro-ear-cushions) |
| `CMF Phone 1 カードホルダー` | CMF by Nothing | ¥2,980 | InStock | shop-all | - | [cmf-phone-1-card-holder](https://jp.nothing.tech/products/cmf-phone-1-card-holder) |
| `CMF Phone 1 ケース` | CMF by Nothing | ¥4,980 | InStock | shop-all | - | [cmf-phone-1-case](https://jp.nothing.tech/products/cmf-phone-1-case) |
| `CMF Speaker M` | CMF by Nothing | ¥15,800 | InStock | shop-all | Sale | [cmf-speaker-m](https://jp.nothing.tech/products/cmf-speaker-m) |
| `CMF Speaker S` | CMF by Nothing | ¥8,800 | InStock | shop-all | Sale | [cmf-speaker-s](https://jp.nothing.tech/products/cmf-speaker-s) |
| `CMF Watch 3 Pro` | CMF by Nothing | ¥9,980 | OutOfStock | shop-all | Sale | [cmf-watch-3-pro](https://jp.nothing.tech/products/cmf-watch-3-pro) |
| `Ear` | Nothing | ¥19,800 | InStock | shop-all | - | [ear](https://jp.nothing.tech/products/ear) |
| `Ear (3)` | Nothing | ¥25,800 | InStock | shop-all | - | [ear-3](https://jp.nothing.tech/products/ear-3) |
| `Ear (3a)` | Nothing | ¥13,800 | InStock | shop-all | Sale | [ear-3a](https://jp.nothing.tech/products/ear-3a) |
| `Ear (a)` | Nothing | ¥7,980 | OutOfStock | shop-all | Sale | [ear-a](https://jp.nothing.tech/products/ear-a) |
| `Ear (Open)` | Nothing | ¥19,800 | InStock | shop-all | - | [ear-open](https://jp.nothing.tech/products/ear-open) |
| `Headphone (1)` | Nothing | ¥39,800 | InStock | shop-all | - | [headphone-1](https://jp.nothing.tech/products/headphone-1) |
| `Headphone (1) Pro` | Nothing | ¥64,800 | InStock | shop-all | - | [headphone-1-pro](https://jp.nothing.tech/products/headphone-1-pro) |
| `Headphone (a)` | Nothing | ¥19,800 | InStock | shop-all | Sale | [headphone-a](https://jp.nothing.tech/products/headphone-a) |
| `キャップ` | Nothing | ¥6,000 | OutOfStock | sitemap-only | - | [nothing-cap](https://jp.nothing.tech/products/nothing-cap) |
| `ヘビーオンス パーカー` | Nothing | ¥15,800 | OutOfStock | shop-all | - | [nothing-hoodie](https://jp.nothing.tech/products/nothing-hoodie) |
| `ラボコート` | Nothing | ¥29,800 | OutOfStock | sitemap-only | - | [nothing-labcoat](https://jp.nothing.tech/products/nothing-labcoat) |
| `Phone (2) ガラスフィルム` | Nothing | ¥2,980 | OutOfStock | sitemap-only | - | [phone-2-screen-protector](https://jp.nothing.tech/products/phone-2-screen-protector) |
| `Phone (2a)` | Nothing | ¥55,800 | InStock | shop-all | - | [phone-2a](https://jp.nothing.tech/products/phone-2a) |
| `Phone (3)` | Nothing | ¥99,800 | InStock | shop-all | Sale | [phone-3](https://jp.nothing.tech/products/phone-3) |
| `Phone (3a)` | Nothing | ¥39,800 | OutOfStock | shop-all | Sale | [phone-3a](https://jp.nothing.tech/products/phone-3a) |
| `Phone (3a) Lite` | Nothing | ¥42,800 | InStock | shop-all | - | [phone-3a-lite](https://jp.nothing.tech/products/phone-3a-lite) |
| `Phone (4a)` | Nothing | ¥58,800 | InStock | shop-all | - | [phone-4a](https://jp.nothing.tech/products/phone-4a) |
| `Phone (4a) Pro` | Nothing | ¥79,800 | InStock | shop-all | - | [phone-4a-pro](https://jp.nothing.tech/products/phone-4a-pro) |
| `Phone (4b)` | Nothing | ¥59,800 | InStock | shop-all | - | [phone-4b](https://jp.nothing.tech/products/phone-4b) |
<!-- AUTO-SYNC:END -->
