"""Reusable UAGC plan-page components (HTML + inline SVG).

Every helper returns an HTML string styled by assets/uagc-plan.css. Documented in
docs/design-system.md. Rules (uagc-brand + dataviz):
- Categorical chart order: Arizona Red #AB0520, then Blue #0076A8 (validated pair).
  Single-series charts use Blue; a highlighted mark uses Arizona Red.
- Polarity (decline/growth): Arizona Red for down, Blue for up, always with a sign and
  an arrow so meaning never rides on color alone.
- Every chart ships a hover tooltip (<title>) and a "Show data" table.
- Text uses text tokens, never the series color.
"""
import html as _html

RED = "#AB0520"
BLUE = "#0076A8"
INK = "#111111"
MUTED = "#53565A"
GRID = "#D0D0CE"

_counter = [0]


def _id(prefix):
    _counter[0] += 1
    return f"{prefix}-{_counter[0]}"


def esc(s):
    return _html.escape(str(s), quote=True)


def fmt(v):
    """Compact number for axes and labels: 1,234 under 10K, else 12K / 1.2M."""
    a = abs(v)
    if a >= 1_000_000:
        return f"{v/1_000_000:.1f}M".replace(".0M", "M")
    if a >= 10_000:
        return f"{v/1000:.0f}K"
    if float(v).is_integer():
        return f"{int(v):,}"
    return f"{v:,.1f}"


# ---------- Text components ----------

def kpi_strip(items):
    """items: [{"value": "57", "label": "Live programs", "note": "Dec 2026", "tone": "default|down|up"}] (max 4)."""
    cells = []
    for it in items[:4]:
        tone = it.get("tone", "default")
        arrow = {"down": '<span class="kpi-arrow" aria-hidden="true">▼</span>',
                 "up": '<span class="kpi-arrow" aria-hidden="true">▲</span>'}.get(tone, "")
        note = f'<span class="kpi-note">{esc(it["note"])}</span>' if it.get("note") else ""
        cells.append(f'<div role="listitem" class="kpi kpi-{tone}"><span class="kpi-value">{arrow}{esc(it["value"])}</span>'
                     f'<span class="kpi-label">{esc(it["label"])}</span>{note}</div>')
    return '<div class="kpi-strip" role="list">' + ''.join(cells) + '</div>'


def takeaways(points, title="At a glance"):
    """Short bullet summary card. points: list of strings (HTML allowed, keep to 3-5)."""
    lis = "".join(f"<li>{p}</li>" for p in points)
    return f'<section class="takeaways" aria-label="{esc(title)}"><h2 class="takeaways-title">{esc(title)}</h2><ul>{lis}</ul></section>'


def callout(kind, title, body_html):
    """kind: info | warning | success | note. Icon + label, never color alone."""
    icon = {"info": "i", "warning": "!", "success": "✓", "note": "•"}.get(kind, "•")
    return (f'<aside class="callout callout-{kind}" role="note"><span class="callout-icon" aria-hidden="true">{icon}</span>'
            f'<div><p class="callout-title">{esc(title)}</p>{body_html}</div></aside>')


def chip(text, tone="neutral"):
    """tone: neutral | red | blue | river | orange | navy."""
    return f'<span class="chip chip-{tone}">{esc(text)}</span>'


def stepper(steps, title=None, start=1):
    """Vertical phase timeline. steps: [{"label": "Decide", "when": "T-26 to T-24", "body": "text"}].
    Badges count from `start` (use start=0 for phase lists numbered from 0); don't repeat numbers in labels."""
    t = f'<p class="figure-title">{esc(title)}</p>' if title else ""
    lis = "".join(
        f'<li class="step"><span class="step-dot" aria-hidden="true">{i+start}</span><div class="step-body">'
        f'<p class="step-head"><strong>{esc(s["label"])}</strong>{" " + chip(s["when"], "navy") if s.get("when") else ""}</p>'
        f'<p class="step-text">{esc(s.get("body", ""))}</p></div></li>'
        for i, s in enumerate(steps))
    return f'<figure class="figure">{t}<ol class="stepper">{lis}</ol></figure>'


def card_grid(cards):
    """cards: [{"title": "...", "body": "...", "tag": "P1", "tone": "red"}] -> responsive grid."""
    out = []
    for c in cards:
        tag = chip(c["tag"], c.get("tone", "neutral")) if c.get("tag") else ""
        out.append(f'<div class="mini-card"><p class="mini-card-title">{tag} {esc(c["title"])}</p><p>{esc(c.get("body", ""))}</p></div>')
    return f'<div class="card-grid">{"".join(out)}</div>'


def _data_table(headers, rows, caption):
    th = "".join(f"<th>{esc(h)}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f'<td{" class=\"num\"" if i else ""}>{esc(c)}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return (f'<details class="data-view"><summary>Show data</summary><div class="table-wrap"><table>'
            f'<caption>{esc(caption)}</caption><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div></details>')


def _figure(title, subtitle, svg, source, table_html, legend=""):
    sub = f'<p class="figure-sub">{esc(subtitle)}</p>' if subtitle else ""
    return (f'<figure class="figure chart"><p class="figure-title">{esc(title)}</p>{sub}{legend}<div class="chart-scroll">{svg}</div>'
            f'<figcaption class="figure-source">{esc(source)}</figcaption>{table_html}</figure>')


# ---------- Charts ----------

def hbar_chart(title, items, source, subtitle=None, unit="", highlight=None, polarity=False, value_fmt=None):
    """Horizontal bars, one series.
    items: [(label, value)]. highlight: label drawn in Arizona Red. polarity=True: negatives
    red with ▼, positives blue with ▲, bars grow from a shared zero line."""
    vf = value_fmt or (lambda v: f"{'+' if polarity and v > 0 else ''}{fmt(v) if not unit == '%' else (('%.1f' % v).rstrip('0').rstrip('.'))}{unit}".replace("-", "−"))
    row_h, bar_h, label_w, val_w, width = 36, 20, 210, 70, 720
    plot_w = width - label_w - val_w
    vals = [v for _, v in items]
    vmin, vmax = min(0, min(vals)), max(0, max(vals))
    span = (vmax - vmin) or 1
    x0 = label_w + plot_w * (-vmin / span)
    h = row_h * len(items) + 8
    parts = [f'<line x1="{x0:.1f}" y1="0" x2="{x0:.1f}" y2="{h-4}" stroke="{GRID}" stroke-width="1"/>']
    for i, (lab, v) in enumerate(items):
        y = i * row_h + (row_h - bar_h) / 2
        w = max(plot_w * abs(v) / span, 2)
        color = RED if (polarity and v < 0) or (highlight and lab == highlight) else BLUE
        x = x0 if v >= 0 else x0 - w
        r = 4
        # rounded data-end, square at baseline
        if v >= 0:
            d = f"M{x:.1f},{y} h{w-r:.1f} q{r},0 {r},{r} v{bar_h-2*r} q0,{r} -{r},{r} h-{w-r:.1f} z"
        else:
            d = f"M{x0:.1f},{y} h-{w-r:.1f} q-{r},0 -{r},{r} v{bar_h-2*r} q0,{r} {r},{r} h{w-r:.1f} z"
        arrow = ("▼ " if v < 0 else "▲ " if v > 0 else "") if polarity else ""
        label_val = arrow + vf(v)
        tx = (x0 + w + 8) if v >= 0 else (x0 + 8 if polarity else x0 - w - 8)
        anchor = "start"
        if polarity and v < 0:
            tx = x0 + 8
        if v == 0:
            d = ""
        parts.append(
            f'<g class="mark"><title>{esc(lab)}: {esc(label_val)}</title>'
            f'<rect x="0" y="{i*row_h}" width="{width}" height="{row_h}" fill="transparent"/>'
            f'<text x="{label_w-12}" y="{y+bar_h/2+5}" text-anchor="end" class="ax">{esc(lab)}</text>'
            + (f'<path d="{d}" fill="{color}"/>' if d else "") +
            f'<text x="{tx:.1f}" y="{y+bar_h/2+5}" text-anchor="{anchor}" class="val">{esc(label_val)}</text></g>')
    svg = (f'<svg class="chart-svg" viewBox="0 0 {width} {h}" role="img" aria-label="{esc(title)}">'
           f'{"".join(parts)}</svg>')
    table = _data_table(["Item", "Value"], [(l, vf(v)) for l, v in items], title)
    return _figure(title, subtitle, svg, source, table)


def line_chart(title, x_labels, series, source, subtitle=None):
    """Up to 2 series on one axis. series: [(name, [values...])] in categorical order (red, blue)."""
    colors = [RED, BLUE]
    width, height, ml, mr, mt, mb = 720, 300, 56, 90, 16, 36
    pw, ph = width - ml - mr, height - mt - mb
    allv = [v for _, vs in series for v in vs]
    top = max(allv)
    step = 10 ** (len(str(int(top))) - 1)
    for m in (1, 2, 2.5, 5, 10):
        if top <= m * step * 4 / 1 and (m * step) * 4 >= top:
            tick = m * step
            break
    else:
        tick = step
    ymax = tick * ((top // tick) + 1)
    n = len(x_labels)
    X = lambda i: ml + pw * i / (n - 1)
    Y = lambda v: mt + ph * (1 - v / ymax)
    parts = []
    t = 0
    while t <= ymax + 1e-9:
        parts.append(f'<line x1="{ml}" x2="{ml+pw}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="{GRID}" stroke-width="1"/>'
                     f'<text x="{ml-8}" y="{Y(t)+4:.1f}" text-anchor="end" class="ax">{fmt(t)}</text>')
        t += tick
    for i, lab in enumerate(x_labels):
        if i % 3 == 0 or i == n - 1:
            parts.append(f'<text x="{X(i):.1f}" y="{height-12}" text-anchor="middle" class="ax">{esc(lab)}</text>')
    for si, (name, vs) in enumerate(series):
        c = colors[si]
        pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vs))
        parts.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
        for i, v in enumerate(vs):
            parts.append(f'<g class="mark"><title>{esc(name)}, {esc(x_labels[i])}: {v:,}</title>'
                         f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="10" fill="transparent"/>'
                         f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4" fill="{c}" stroke="#fff" stroke-width="2" class="dot"/></g>')
        parts.append(f'<text x="{X(n-1)+10:.1f}" y="{Y(vs[-1])+4:.1f}" class="val">{esc(name)} {fmt(vs[-1])}</text>')
    legend = '<p class="legend">' + "".join(
        f'<span class="legend-item"><span class="swatch" style="background:{colors[i]}"></span>{esc(nm)}</span>'
        for i, (nm, _) in enumerate(series)) + "</p>"
    svg = f'<svg class="chart-svg" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title)}">{"".join(parts)}</svg>'
    table = _data_table(["Month"] + [nm for nm, _ in series],
                        [[x_labels[i]] + [f"{vs[i]:,}" for _, vs in series] for i in range(n)], title)
    return _figure(title, subtitle, svg, source, table, legend)


def segmented_bar(title, parts, source, subtitle=None):
    """Part-to-whole in one bar (<= 4 parts). parts: [(label, value)]. Uses red, blue, then
    texture-free navy/gray steps with direct labels in the legend (identity never color-alone)."""
    colors = [RED, BLUE, "#0C234B", "#98A4AE"]
    total = sum(v for _, v in parts) or 1
    width, h = 720, 40
    x, segs = 0.0, []
    for i, (lab, v) in enumerate(parts):
        w = width * v / total
        segs.append(f'<g class="mark"><title>{esc(lab)}: {v:,} ({v/total:.0%})</title>'
                    f'<rect x="{x:.1f}" y="0" width="{max(w-2,1):.1f}" height="{h}" rx="4" fill="{colors[i]}"/></g>')
        x += w
    legend = '<p class="legend">' + "".join(
        f'<span class="legend-item"><span class="swatch" style="background:{colors[i]}"></span>{esc(l)} <strong>{v:,}</strong></span>'
        for i, (l, v) in enumerate(parts)) + "</p>"
    svg = f'<svg class="chart-svg" viewBox="0 0 {width} {h}" role="img" aria-label="{esc(title)}">{"".join(segs)}</svg>'
    table = _data_table(["Part", "Count"], [(l, f"{v:,}") for l, v in parts], title)
    return _figure(title, subtitle, svg, source, table, legend)
