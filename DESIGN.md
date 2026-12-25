---
name: nothing-cmf-design-system
version: 2026.12.25
brand: Nothing Technology / CMF by Nothing
source: https://jp.nothing.tech/
license: MIT
spec: design.md/v1
tokens:
  color:
    surface:
      canvas_light: "#FFFFFF"
      canvas_subtle: "#F5F5F5"
      canvas_dark: "#000000"
      surface_elevated_dark: "#141414"
      surface_glass: "rgba(255, 255, 255, 0.72)"
      surface_glass_dark: "rgba(20, 20, 20, 0.78)"
    ink:
      primary_light: "#0A0A0A"
      secondary_light: "#5C5C5C"
      primary_dark: "#F5F5F5"
      secondary_dark: "#9E9E9E"
    border:
      hairline_light: "#E5E5E5"
      hairline_dark: "#262626"
      dotted_matrix: "#CCCCCC"
    accent:
      nothing_red: "#D71921"
      glyph_white: "#FFFFFF"
      cmf_orange: "#FF4F00"
      cmf_turquoise: "#00A6A6"
      cmf_light_green: "#A8D5BA"
      cmf_coral: "#FF6B5B"
      nothing_yellow: "#F7D117"
      nothing_pink: "#F2A7C6"
      nothing_blue: "#3B6EF5"
  typography:
    display_dot: "'Ndot 55', 'DotGothic16', 'Space Mono', monospace"
    ui_sans: "'Geist', 'Inter', 'Noto Sans JP', -apple-system, sans-serif"
    mono_tech: "'Geist Mono', 'JetBrains Mono', 'Space Mono', monospace"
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
---

# DESIGN.md — Nothing & CMF by Nothing Design System

AI coding agents, UI generators (Claude Code, Cursor, OpenAI Codex, Gemini, Google Stitch, Hermes Agent), and designers should treat this document as the canonical visual and industrial design specification for **Nothing** and **CMF by Nothing**.

Companion product encyclopedia: [`CATALOG.md`](./CATALOG.md) (all 64 verified products from `jp.nothing.tech`).
Companion agent workflow skill: [`SKILL.md`](./SKILL.md).

## 1. Visual Theme & Atmosphere

Nothing's design language is **Industrial Brutalist Minimalism meets Hardware Transparency**—heavily inspired by 1970s laboratory/factory-floor instruments (e.g., Dieter Rams' functionalism, IBM factory uniforms, Teenage Engineering's tactile controls, and Massimo Vignelli's subway-map modularity).

* **Core Mood (Nothing Mainline)**: Stark, honest, monochrome-first (`#FFFFFF` / `#000000`), high-contrast, utilitarian yet playful. Every visual element should look like it has a physical mechanical purpose—no decorative gradients, no glossy drop shadows, no generic SaaS fluff.
* **Core Mood (CMF by Nothing Sub-brand)**: Approachable industrial modularity. Matte tactile surfaces punctuated by high-chroma **CMF Orange (`#FF4F00`)**, **Turquoise**, **Light Green**, and **Coral**, emphasizing physical dials, sliders, and swappable parts.
* **Software Philosophy (Nothing OS 5.0 / Android 17)**: Wallpaper-aware calm surfaces, **Geist** system typography, hardware-blueprint **Micrographics** and bold **Gooey** clock faces, transparent widgets, and distraction-free **Glyph** / **Away Time** / **Essential AI** minimalism.

## 2. Color Palette & Roles

| Role | Token | Hex / Value | Usage Rule |
| :--- | :--- | :--- | :--- |
| **Light Canvas** | `canvas_light` | `#FFFFFF` | Primary light-mode background (`jp.nothing.tech` storefront, spec sheets). |
| **Subtle Surface** | `canvas_subtle` | `#F5F5F5` | Product cards, spec table alternate rows, recessed technical panels. |
| **Dark Canvas** | `canvas_dark` | `#000000` | Primary dark-mode / Nothing OS OLED background. Pure `#000000`, never muddy navy. |
| **Dark Elevated** | `surface_elevated_dark` | `#141414` | Dark-mode cards, modals, and hardware widget tiles. |
| **Primary Ink** | `primary_light` / `primary_dark` | `#0A0A0A` / `#F5F5F5` | High-contrast headings and body copy (WCAG AAA target). |
| **Secondary Ink** | `secondary_light` / `secondary_dark` | `#5C5C5C` / `#9E9E9E` | Technical metadata, SKU codes, footnotes, captions. |
| **Hairline Border** | `hairline_light` / `hairline_dark` | `#E5E5E5` / `#262626` | 1px structural dividers separating modular "islands" (subway-map grid). |
| **Nothing Red** | `nothing_red` | `#D71921` | **Strict micro-accent only**: recording indicator dots, right-channel `(R)` marker, live status pulse, primary alert badges. Never use as a full-screen background. |
| **CMF Orange** | `cmf_orange` | `#FF4F00` | CMF sub-brand signature accent for dials, sliders, badges, and CMF CTAs. |
| **Pop Hardware Tints** | `nothing_yellow` / `nothing_pink` / `nothing_blue` | `#F7D117` / `#F2A7C6` / `#3B6EF5` | Used strictly for `(a)` series product colorways (`Ear (a)`, `Ear (3a)`, `Headphone (a)`, `Phone (4a)`), paired with monochrome chrome. |

## 3. Typography Rules

Nothing pairs **industrial dot-matrix display accents** with **clean Neo-Grotesque UI sans** and **tabular monospace technical labels**.

1. **Display / Hardware Accent (`display_dot`)**: `'Ndot 55', 'DotGothic16', 'Space Mono', monospace`
   * Use for hero numerals, model identifiers (`Phone (4a) Pro`, `Headphone (1) Pro`), status counters, and Glyph Matrix / Micrographics readouts.
   * **Never** use dot-matrix fonts for multi-line body paragraphs or dense tables.
2. **Primary UI & Body (`ui_sans`)**: `'Geist', 'Inter', 'Noto Sans JP', sans-serif`
   * Adopted natively across **Nothing OS 5.0** for settings, cards, navigation, and Japanese/English body copy.
   * Line-height: `1.5`–`1.65` for prose, `1.15` for headlines; tight tracking (`-0.02em`) on headings.
3. **Technical Metadata (`mono_tech`)**: `'Geist Mono', 'JetBrains Mono', 'Space Mono', monospace`
   * Use uppercase (`letter-spacing: 0.08em`, `0.75rem`) for hardware specs (`5080 MAH`, `IP68`, `LDAC`, `BT 6.1`, `137 MINI-LED`), prices (`¥79,800`), and grid coordinates.
   * Always enable `font-variant-numeric: tabular-nums` for prices, timers, and spec tables.

## 4. Component Stylings

### Buttons & CTAs
* **Primary CTA**: High-contrast pill (`border-radius: 9999px`) — solid `#0A0A0A` with `#FFFFFF` text on light canvas (inverted on dark canvas). Zero box-shadow; hover shifts opacity or swaps border/fill cleanly.
* **Secondary / Spec CTA**: 1px solid hairline outline pill (`transparent` fill, `#0A0A0A` border & text), uppercase monospace label.
* **Destructive / Record Action**: Circular or pill control with a `6px`–`8px` solid **`#D71921` red dot** indicator (referencing `Ear (3)` `TALK` and `Ear (note)` `RECORD` hardware buttons).

### Cards & Modular Islands
* **Storefront / Spec Cards**: Flat `#F5F5F5` (light) or `#141414` (dark) surface, `1px` hairline border, `16px` radius (or `0px` sharp technical grid cells for comparison matrices). Zero blur shadows.
* **OS / Glass Widgets**: `24px` corner radius, subtle `backdrop-filter: blur(12px)` over monochrome dot-grid or wallpaper-aware tint, mimicking transparent polycarbonate over internal circuitry.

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
2. **Level 1 (Recessed / Island)**: `#F5F5F5` (light) or `#141414` (dark) separated by a `1px` hairline border—never `box-shadow`.
3. **Level 2 (Translucent Overlay / Glass)**: `rgba(255,255,255,0.72)` or `rgba(20,20,20,0.78)` with `backdrop-filter: blur(12px)` and `1px` crisp inner border, evoking transparent acrylic/glass over PCB layers.
4. **Level 3 (Active Signal)**: Pure white Glyph LED glow or `#D71921` red status dot.

## 7. Do's and Don'ts

### Do's
* **Do** anchor every UI in `#FFFFFF`/`#000000`/`#F5F5F5`/`#141414` monochrome first, then add at most one accent (`#D71921` for Nothing, `#FF4F00` for CMF).
* **Do** use parentheses in official Nothing product names exactly as styled: `Phone (4a) Pro`, `Headphone (1) Pro`, `Ear (3)`, `Ear (open)`.
* **Do** use tabular monospace (`Geist Mono` / `JetBrains Mono`) for numbers, specs, prices, and timestamps.
* **Do** make interactive states feel mechanical and instantaneous (`120ms`–`180ms` cubic-bezier, crisp borders, tactile detents).
* **Do** honor WCAG AA/AAA contrast (`>= 4.5:1` for body, `>= 7:1` for primary monochrome ink).

### Don'ts
* **Don't** use neon rainbow gradients, glassmorphic purple/blue "AI SaaS" glows, or heavy blurred drop shadows.
* **Don't** overuse `#D71921` Nothing Red—it is a precision hardware dot/signal, not a marketing banner background.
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
  > *"Using `DESIGN.md` (Nothing mainline dark mode / CMF light mode), build a product comparison card for `Phone (4a) Pro` and `Phone (3)` using exact specs from `CATALOG.md`. Use `Geist` + `Geist Mono`, 1px hairline borders, zero drop shadows, and a single `#D71921` live-status dot."*

---

<!-- AUTO-SYNC:START -->
## 10. Live Synced Brand & Lineup Snapshot (`jp.nothing.tech`)

* **Last Verified Sync (JST)**: `2026-12-25 15:31 JST`
* **Active Sitemap Products**: **30** (`shop-all`: 27, `sale`: 9)
* **Official Support Guide Models**: **26**
* **Current OS Page**: `Nothing OS 5.0`

| Product | Price (JPY) | Status | Sale | URL |
| :--- | ---: | :--- | :--- | :--- |
| `cmf-buds-2` | N/A | Unknown | - | [cmf-buds-2](https://jp.nothing.tech/products/cmf-buds-2) |
| `cmf-buds-2a` | N/A | Unknown | - | [cmf-buds-2a](https://jp.nothing.tech/products/cmf-buds-2a) |
| `cmf-buds-pro-2` | N/A | Unknown | Sale | [cmf-buds-pro-2](https://jp.nothing.tech/products/cmf-buds-pro-2) |
| `cmf-clip-pro` | N/A | Unknown | - | [cmf-clip-pro](https://jp.nothing.tech/products/cmf-clip-pro) |
| `cmf-headphone-pro` | N/A | Unknown | - | [cmf-headphone-pro](https://jp.nothing.tech/products/cmf-headphone-pro) |
| `cmf-headphone-pro-ear-cushions` | N/A | Unknown | - | [cmf-headphone-pro-ear-cushions](https://jp.nothing.tech/products/cmf-headphone-pro-ear-cushions) |
| `cmf-phone-1-card-holder` | N/A | Unknown | - | [cmf-phone-1-card-holder](https://jp.nothing.tech/products/cmf-phone-1-card-holder) |
| `cmf-phone-1-case` | N/A | Unknown | - | [cmf-phone-1-case](https://jp.nothing.tech/products/cmf-phone-1-case) |
| `cmf-speaker-m` | N/A | Unknown | Sale | [cmf-speaker-m](https://jp.nothing.tech/products/cmf-speaker-m) |
| `cmf-speaker-s` | N/A | Unknown | Sale | [cmf-speaker-s](https://jp.nothing.tech/products/cmf-speaker-s) |
| `cmf-watch-3-pro` | N/A | Unknown | Sale | [cmf-watch-3-pro](https://jp.nothing.tech/products/cmf-watch-3-pro) |
| `ear` | N/A | Unknown | - | [ear](https://jp.nothing.tech/products/ear) |
| `ear-3` | N/A | Unknown | - | [ear-3](https://jp.nothing.tech/products/ear-3) |
| `ear-3a` | N/A | Unknown | Sale | [ear-3a](https://jp.nothing.tech/products/ear-3a) |
| `ear-a` | N/A | Unknown | Sale | [ear-a](https://jp.nothing.tech/products/ear-a) |
| `ear-open` | N/A | Unknown | - | [ear-open](https://jp.nothing.tech/products/ear-open) |
| `headphone-1` | N/A | Unknown | - | [headphone-1](https://jp.nothing.tech/products/headphone-1) |
| `headphone-1-pro` | N/A | Unknown | - | [headphone-1-pro](https://jp.nothing.tech/products/headphone-1-pro) |
| `headphone-a` | N/A | Unknown | Sale | [headphone-a](https://jp.nothing.tech/products/headphone-a) |
| `nothing-cap` | N/A | Unknown | - | [nothing-cap](https://jp.nothing.tech/products/nothing-cap) |
| `nothing-hoodie` | N/A | Unknown | - | [nothing-hoodie](https://jp.nothing.tech/products/nothing-hoodie) |
| `nothing-labcoat` | N/A | Unknown | - | [nothing-labcoat](https://jp.nothing.tech/products/nothing-labcoat) |
| `phone-2-screen-protector` | N/A | Unknown | - | [phone-2-screen-protector](https://jp.nothing.tech/products/phone-2-screen-protector) |
| `phone-2a` | N/A | Unknown | - | [phone-2a](https://jp.nothing.tech/products/phone-2a) |
| `phone-3` | N/A | Unknown | Sale | [phone-3](https://jp.nothing.tech/products/phone-3) |
| `phone-3a` | N/A | Unknown | Sale | [phone-3a](https://jp.nothing.tech/products/phone-3a) |
| `phone-3a-lite` | N/A | Unknown | - | [phone-3a-lite](https://jp.nothing.tech/products/phone-3a-lite) |
| `phone-4a` | N/A | Unknown | - | [phone-4a](https://jp.nothing.tech/products/phone-4a) |
| `phone-4a-pro` | N/A | Unknown | - | [phone-4a-pro](https://jp.nothing.tech/products/phone-4a-pro) |
| `phone-4b` | N/A | Unknown | - | [phone-4b](https://jp.nothing.tech/products/phone-4b) |
<!-- AUTO-SYNC:END -->
