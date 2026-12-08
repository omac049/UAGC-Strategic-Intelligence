# UAGC Strategic Intelligence design system

How the hub and plan pages look and behave. It applies the UAGC brand skill (internal-report surface) and the UAGC AI formats guide. Updated December 8, 2026.

## Files

| File | What it holds |
|---|---|
| `assets/uagc-brand.css` | Brand tokens (colors, font stack) and report rules: tables, links, Bootstrap overrides. Every page loads it. |
| `assets/uagc-plan.css` | Plan-page tokens (spacing, radius, elevation, motion) and components. Loaded after the brand file. |
| `scripts/plan_components.py` | Python helpers that output each component's HTML or inline SVG. |
| `scripts/build_plan_pages.py` | Builds every plan page from its markdown and adds the generic UX layer. |
| `scripts/page_extras/<page>.py` | Optional per-page KPIs, takeaways, and charts. |

## Tokens

| Category | Tokens |
|---|---|
| Brand colors | Arizona Red `#AB0520` (hover `#990019`), Arizona Blue `#0C234B` (dark `#05193C`), Blue `#0076A8`, Sky `#81D3EB`, River `#007D8A`, Orange `#EF9600` (warnings only), Purple `#621244` (visited links only) |
| Neutrals | Black `#111111` body text, Dark Gray `#53565A` captions, Light Gray `#D0D0CE` borders, Light Gray 30 `#F1F1F0` module fill |
| Type | `'Proxima Nova', 'Helvetica Neue', Helvetica, Arial, sans-serif`; body 16/24; captions 12–14; KPI value 32/40 bold; labels 12/16 uppercase |
| Spacing | 8-point grid: `--space-1` 4 to `--space-7` 64 |
| Radius | `--radius` 8px for cards, tables, figures; `--radius-pill` for chips and pills |
| Elevation | `--elev-1` resting cards and figures; `--elev-2` hover and floating buttons |
| Motion | `--motion-fast` 120ms, `--motion` 200ms; turned off under `prefers-reduced-motion` |
| Focus | 3px Sky ring on every focusable element |

## Generic UX layer (every plan page, automatic)

| Component | Behavior |
|---|---|
| Sticky top bar | Breadcrumb back to the hub, plus a "Print or save PDF" button that opens every data table first |
| Reading progress | 4px Arizona Red bar at the top of the window |
| Contents rail | Sticky, collapsible, with the current section highlighted as you scroll; collapsed by default on phones |
| Section badges | `## 3. Title` renders a red number badge beside the heading |
| Heading anchors | A `#` link appears on hover for sharing a section |
| Callouts | Blockquotes become callouts; ones starting with **Superseded** or **Archived** use the warning style |
| Delta chips | Table cells holding only `−12%` or `+8%` get ▼ or ▲ and red or blue text |
| Priority and risk chips | Cells holding only P0–P3 or High / Medium / Low become chips |
| Tables | Arizona Blue header, alternating rows, right-aligned numbers, row hover, horizontal scroll on small screens |
| Back to top | Red round button after 600px of scroll |
| Print | Letter size, 0.5in margins; nav, contents, and buttons hidden; cards don't split across pages |

## Components (scripts/plan_components.py)

| Component | Use when | Rules |
|---|---|---|
| `kpi_strip(items)` | The page has 2–4 headline numbers | Max 4 tiles. `tone` "down" or "up" adds ▼ or ▲. Each tile gets a note with its period or source. |
| `takeaways(points)` | Opening summary | 3–5 short sentences, shown first on the page |
| `callout(kind, title, body)` | A warning, decision, or note that must stand out | kind: info, warning, success, note. Icon plus title, never color alone. |
| `chip(text, tone)` | Status, priority, or phase labels | tones: neutral, red, blue, river, orange (warnings only), navy |
| `stepper(steps)` | Phases or a timeline | Each step has a label, an optional "when" chip, and one sentence |
| `card_grid(cards)` | 3–8 parallel items such as pillars or programs | Short title plus one line; optional tag chip |
| `hbar_chart(...)` | Compare values across categories, or show change (`polarity=True`) | One series in Blue; `highlight` puts one bar in Arizona Red; polarity uses red ▼ for decline and blue ▲ for growth |
| `line_chart(...)` | Monthly trend for 1–2 series | Arizona Red then Blue (palette validated for color-vision deficiency); legend plus end labels; one axis only |
| `segmented_bar(...)` | Part-to-whole for 4 or fewer parts | Legend carries labels and counts |

Every chart has a title, a one-line subtitle, a source line ("Source · As of · Grain"), hover tooltips, and a "Show data" table.

## Content rules

- First mention: University of Arizona Global Campus, then UAGC. Never "UA Global", "U of A Global", or "Arizona Global".
- Dates as Month DD, YYYY. Oxford comma.
- The repository is public. Show leads, enrollments, and RFIs only as percentages or indexes, never as raw counts.
- Use Search Console clicks for traffic. GA4 sessions broke on June 25, 2026.
