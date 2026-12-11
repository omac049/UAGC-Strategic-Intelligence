"""Visual edition of UAGC-Domain-Migration-SEO-Plan.md.

Every figure here comes from that markdown file. Public repo: Semrush estimates, Search
Console percentages and referring-domain counts only; no lead, enrollment or RFI counts.
"""
import math
import visual_kit as k
from visual_kit import RED, BLUE, SKY, RIVER, NAVY, TAN, GRAY, NAVY_DARK, LINE, SILVER, esc

OUT = "UAGC-Domain-Migration-Visual.html"
MD = "UAGC-Domain-Migration-SEO-Plan.md"


def hero():
    art = f"""
<svg viewBox="0 0 1100 200" role="img" aria-label="uagc.edu redirects in one hop to a University of Arizona subdomain" class="svg-t">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{SKY}"/></marker></defs>
  <rect x="2" y="60" width="300" height="80" rx="40" fill="none" stroke="rgba(255,255,255,.45)" stroke-width="2"/>
  <text x="152" y="109" text-anchor="middle" fill="#fff" font-size="30" font-weight="700">uagc.edu</text>
  <text x="152" y="168" text-anchor="middle" fill="rgba(255,255,255,.6)" font-size="14">Retiring domain and brand</text>
  <path d="M320 100 C 470 20, 630 20, 772 96" fill="none" stroke="{SKY}" stroke-width="3" class="flow-dash" marker-end="url(#ah)"/>
  <rect x="490" y="18" width="116" height="34" rx="17" fill="{RED}"/>
  <text x="548" y="41" text-anchor="middle" fill="#fff" font-size="16" font-weight="700">301 · one hop</text>
  <rect x="790" y="60" width="308" height="80" rx="40" fill="#fff"/>
  <text x="944" y="109" text-anchor="middle" fill="{NAVY}" font-size="28" font-weight="700">global.arizona.edu</text>
  <text x="944" y="168" text-anchor="middle" fill="rgba(255,255,255,.6)" font-size="14">Placeholder name for the new subdomain</text>
</svg>"""
    return f"""<header class="v-hero"><div class="wrap">
  <p class="v-eyebrow">University of Arizona Global Campus · Domain migration SEO plan</p>
  <h1>Move the domain. <em>Keep the search equity.</em></h1>
  <p class="dek">uagc.edu is retiring as a domain and as a brand. Redirects can carry rankings. They can't carry demand for a name people stop searching for. This is the plan for both.</p>
  <p class="meta"><span class="v-tag">Draft v1.2</span><span>As of <b>{k.AS_OF}</b></span><span>Internal working document</span><span>Destination not yet confirmed by the University</span></p>
  <div class="v-hero-art">{art}</div>
  {k.stats([
      ('~<span data-count="156" data-suf="K">156K</span>', "estimated organic visits a month across every uagc.edu host", ""),
      ('<span data-count="6162">6,162</span>', "referring domains, including Wikipedia, Forbes, US News and NIH", ""),
      ('<span data-count="62" data-suf="%">62%</span>', "of top-query clicks are branded, tied to a name that is going away", ""),
      ('−10 to −30<small>%</small>', "expected non-brand dip for 2 to 4 months after cutover", "red"),
  ])}
</div></header>"""


def ch_stake():
    pts = [(0, 335.0, "Jul 2025"), (4, 380.5, "Nov 2025"), (7, 260.7, "Feb 2026"), (9, 291.7, "Apr 2026"),
           (12, 194.3, "Jul 2026"), (14, 161.8, "Sep 2026"), (16, 155.7, "Nov 2026")]
    W, H, ml, mr, mt, mb = 1000, 400, 56, 120, 30, 44
    pw, ph = W - ml - mr, H - mt - mb
    X = lambda i: ml + pw * i / 16
    Y = lambda v: mt + ph * (1 - v / 400)
    line = " ".join(f"{'M' if n == 0 else 'L'}{X(i):.1f} {Y(v):.1f}" for n, (i, v, _) in enumerate(pts))
    area = line + f" L{X(16):.1f} {Y(0):.1f} L{X(0):.1f} {Y(0):.1f} Z"
    grid = "".join(f'<line x1="{ml}" x2="{ml+pw}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="{LINE}"/>'
                   f'<text x="{ml-10}" y="{Y(t)+5:.1f}" text-anchor="end" font-size="13" fill="{GRAY}">{t}K</text>' for t in (0, 100, 200, 300, 400))
    dots = "".join(f'<g class="svg-tip"><circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="6" fill="{RED}" stroke="#fff" stroke-width="2"/><title>{l}: {v:,.1f}K est. visits</title></g>'
                   f'<text x="{X(i):.1f}" y="{H-16}" text-anchor="middle" font-size="13" fill="{GRAY}">{l}</text>' for i, v, l in pts)
    notes = "".join(
        f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{mt}" y2="{Y(0):.1f}" stroke="{NAVY}" stroke-dasharray="4 5"/>'
        f'<text x="{X(i)+8:.1f}" y="{mt+14}" font-size="13" font-weight="700" fill="{NAVY}">{a}</text>'
        f'<text x="{X(i)+8:.1f}" y="{mt+32}" font-size="13" fill="{GRAY}">{b}</text>'
        for i, a, b in ((5, "Dec 2025", "Sharpest drop"), (10, "May 2026", "Second drop")))
    svg = f"""<svg viewBox="0 0 {W} {H}" role="img" aria-label="Estimated monthly organic traffic to uagc.edu, July 2025 to November 2026" class="svg-t draw">
  <defs><linearGradient id="fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{RED}" stop-opacity=".22"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient></defs>
  {grid}<path d="{area}" fill="url(#fa)"/>{notes}
  <path class="ln" d="{line}" fill="none" stroke="{RED}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>{dots}
  <text x="{X(16)+14:.1f}" y="{Y(155.7)-6:.1f}" font-size="30" font-weight="800" fill="{RED}">−54%</text>
  <text x="{X(16)+14:.1f}" y="{Y(155.7)+14:.1f}" font-size="13" fill="{GRAY}">since Jul 2025</text>
</svg>"""
    table = k.data_table(["Month", "Ranking keywords", "Est. organic traffic"], [
        ("Jul 2025 (audit)", "~140,000", "~335,000"), ("Nov 2025", "109,404", "380,507"), ("Feb 2026", "77,667", "260,723"),
        ("Apr 2026", "81,272", "291,683"), ("Jul 2026", "52,875", "194,272"), ("Sep 2026", "47,348", "161,788"), ("Nov 2026", "39,987", "155,730")])
    cards = f"""<div class="grid3 rv" style="margin-top:32px">
  <div class="card"><h3>Measure against the slope</h3><p>The domain was already falling before any move. Post-launch dips must be read against this trend, or the migration gets blamed for decline it didn't cause.</p></div>
  <div class="card"><h3>Program pages are the exception</h3><p>/online-degrees/ held steady at about 6,900 visits a month even as its keyword count halved. These are the revenue pages to protect first.</p></div>
  <div class="card"><h3>93% show an AI Overview</h3><p>Almost every keyword uagc.edu still ranks for now has an AI answer above it. The naming and entity work in chapters 9 and 10 matters as much as the redirects.</p></div>
</div>"""
    body = f'<div class="panel rv"><div class="scroll-x">{svg}</div><p class="src">Source: Semrush US Organic Research · As of November 2026 · Grain: estimated monthly organic visits, all uagc.edu hosts</p>{table}</div>{cards}'
    return k.chapter("stake", "01", "What's at stake", "A domain that is already sliding",
                     "The move starts from a falling baseline: 54% of estimated traffic and 72% of ranking keywords gone since July 2025.", body, split=True)


def ch_iceberg():
    hosts = [("www.uagc.edu", 49.3, "Marketing site, programs, blog"), ("myuagc.uagc.edu", 29.2, "Student login portal"),
             ("writingcenter.uagc.edu", 9.7, "Writing guides, thesis generator"), ("equella.uagc.edu", 5.7, "Curriculum PDFs"),
             ("student.uagc.edu", 5.1, "Student hub"), ("apply and others", 1.0, "Application and utility hosts")]
    top, total_h = 30, 440
    poly = "280,30 345,85 380,140 440,195 470,247 520,300 535,360 480,425 400,458 300,470 200,460 110,420 40,350 60,290 100,247 140,195 195,150 225,85"
    fills = ["#FFFFFF", "#0076A8", "#2A8FBA", "#55A8CB", "#81D3EB", "#B5E5F3"]
    y, slabs, labels = top, [], []
    for (name, share, _), fill in zip(hosts, fills):
        h = total_h * share / 100
        slabs.append(f'<rect x="0" y="{y:.1f}" width="560" height="{h+.5:.1f}" fill="{fill}"/>')
        mid = y + h * (0.7 if y == top else 0.5)
        if share > 9:
            col = NAVY if fill in ("#FFFFFF", "#55A8CB") else "#fff"
            labels.append(f'<text x="280" y="{mid-2:.1f}" text-anchor="middle" font-size="{34 if share > 20 else 22}" font-weight="800" fill="{col}">{share:g}%</text>'
                          f'<text x="280" y="{mid+18:.1f}" text-anchor="middle" font-size="14" fill="{col}">{name}</text>')
        y += h
    water = top + total_h * 0.493
    svg = f"""<svg viewBox="0 0 560 500" role="img" aria-label="Iceberg: 49.3% of organic traffic is on www above the waterline; the rest sits on other hosts below it" class="svg-t">
  <defs><clipPath id="berg"><polygon points="{poly}"/></clipPath>
  <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0C234B"/><stop offset="1" stop-color="#05193C"/></linearGradient></defs>
  <rect width="560" height="{water:.1f}" fill="#EAF6FA" rx="12"/>
  <rect y="{water:.1f}" width="560" height="{500-water:.1f}" fill="url(#sea)"/>
  <g clip-path="url(#berg)">{''.join(slabs)}</g>
  <polygon points="{poly}" fill="none" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>
  {''.join(labels)}
  <path d="M0 {water:.1f} q35 -8 70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0" fill="none" stroke="{SKY}" stroke-width="3"/>
  <text x="20" y="34" font-size="13" font-weight="700" fill="{NAVY}" letter-spacing="1">ABOVE: USUALLY COVERED</text>
  <text x="20" y="484" font-size="13" font-weight="700" fill="{SKY}" letter-spacing="1">BELOW: OFTEN FORGOTTEN</text>
</svg>"""
    lis = "".join(f'<li><b>{s:g}%</b><span><strong>{esc(n)}</strong>{esc(d)}</span></li>' for n, s, d in hosts)
    body = f"""<div class="berg rv"><div class="panel" style="padding:0;overflow:hidden">{svg}</div>
<div><ul class="berg-list">{lis}</ul>
<p class="src">Slab height is proportional to each host's share of estimated organic visits. Source: Semrush US Organic Research · As of November 2026</p>
<p style="margin-top:20px">The Writing Center, Equella PDFs and student portals are often run by different teams on different platforms. Each one needs its own owner, redirect map and Change of Address request.</p></div></div>"""
    return k.chapter("iceberg", "02", "Where the traffic lives", "Half of it is below the waterline",
                     "Only 49% of organic traffic lands on www. Student portals, the Writing Center and curriculum PDFs carry the rest, and they are the hosts most often left out of a migration.", body, tone="gray", split=True)


def ch_destination():
    def meter(rows):
        return '<div class="meter">' + "".join(
            f'<span>{esc(l)}</span><span class="pips" role="img" aria-label="{n} of 4">' + "".join(f'<i class="{"on" if i < n else ""}"></i>' for i in range(4)) + "</span>"
            for l, n in rows) + "</div>"
    opts = [
        ("A", "Dedicated subdomain", "global.arizona.edu", True,
         "Clean path-for-path move, each host can roll back on its own, and UAGC degrees stay distinct from Arizona Online.",
         [("1:1 URL mapping", 4), ("Easy rollback", 4), ("Inherits arizona.edu authority", 2), ("Avoids Arizona Online overlap", 4)]),
        ("B", "Merge into Arizona Online", "online.arizona.edu/…", False,
         "One online brand on a strong host, but program overlap forces many-to-one redirects and a deeper, longer dip.",
         [("1:1 URL mapping", 1), ("Easy rollback", 1), ("Inherits arizona.edu authority", 3), ("Avoids Arizona Online overlap", 1)]),
        ("C", "Subfolder on the main site", "www.arizona.edu/global/", False,
         "Strongest immediate authority, but tied to the main site's CMS, governance and release calendar.",
         [("1:1 URL mapping", 3), ("Easy rollback", 2), ("Inherits arizona.edu authority", 4), ("Avoids Arizona Online overlap", 3)]),
    ]
    cards = "".join(
        f'<div class="opt{" pick" if pick else ""}">' + (f'<span class="ribbon chip red">Chosen for this plan</span>' if pick else '<span class="ribbon chip gray">Alternative</span>') +
        f'<h3 style="font-size:26px;line-height:32px;margin-top:8px">{l}. {esc(t)}</h3><span class="url">{esc(u)}</span><p style="margin:0;font-size:15px;line-height:23px">{esc(d)}</p>{meter(m)}</div>'
        for l, t, u, pick, d, m in opts)
    body = f"""<div class="grid3 rv">{cards}</div>
<p class="src rv" style="margin-top:28px">Meters are a qualitative read of the pros and cons in section 3 of the plan, not measured scores. Arizona Online (online.arizona.edu) already draws about 261,000 estimated visits a month on many of the same program terms.</p>
<div class="grid2 rv" style="margin-top:40px;align-items:center">
  <p class="quote">A path-for-path move is the single biggest predictor of a <em>clean migration.</em></p>
  <div><h3>Decide these now, whichever route wins</h3><p>The final brand name and whether "Global Campus" survives. A new hostname for every uagc.edu subdomain. And confirmation that uagc.edu stays registered permanently.</p></div>
</div>"""
    return k.chapter("destination", "03", "Destination", "Three routes onto arizona.edu",
                     "The University hasn't confirmed where UAGC lands, so the plan is built on the option that is best for SEO and explains what changes under the other two.", body, split=True)


def ch_architecture():
    olds = ["www.uagc.edu", "myuagc.uagc.edu", "writingcenter.uagc.edu", "equella.uagc.edu", "student.uagc.edu", "apply.uagc.edu"]
    news = ["global.arizona.edu", "my.global.arizona.edu", "writingcenter.global.arizona.edu", "Public files path + canonical header", "Student host (to name)", "Apply host (to name)"]
    W, H = 1100, 640
    x_old, x_edge, x_new, bw, bh = 250, 560, 760, 240, 44
    y0, gap = 150, 64
    parts = [f"""<defs><marker id="a2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{SKY}"/></marker>
<marker id="a3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#FF8A9A"/></marker></defs>"""]
    # column headers
    for x, w, t in ((20, 190, "LEGACY"), (x_old, bw, "RETIRING HOSTS"), (x_edge - 10, 150, "REDIRECT LAYER"), (x_new, 320, "NEW HOSTS (PLACEHOLDERS)")):
        parts.append(f'<text x="{x}" y="96" font-size="13" font-weight="700" letter-spacing="1.5" fill="{SKY}">{t}</text>')
    # search console band
    parts.append(f'<rect x="{x_old}" y="20" width="{x_new+320-x_old}" height="44" rx="22" fill="rgba(129,211,235,.12)" stroke="{SKY}" stroke-dasharray="4 5"/>'
                 f'<text x="{(x_old+x_new+320)/2}" y="48" text-anchor="middle" font-size="15" fill="#fff"><tspan font-weight="700">Search Console:</tspan> Change of Address for every host, plus Bing Site Move</text>')
    # edge
    eh = gap * 5 + bh + 40
    parts.append(f'<rect x="{x_edge}" y="{y0-20}" width="130" height="{eh}" rx="14" fill="{RED}"/>'
                 f'<text x="{x_edge+65}" y="{y0+eh/2-44}" text-anchor="middle" font-size="34" font-weight="800" fill="#fff">301</text>'
                 f'<text x="{x_edge+65}" y="{y0+eh/2-18}" text-anchor="middle" font-size="14" fill="#fff">Server or</text>'
                 f'<text x="{x_edge+65}" y="{y0+eh/2}" text-anchor="middle" font-size="14" fill="#fff">CDN edge</text>'
                 f'<text x="{x_edge+65}" y="{y0+eh/2+30}" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">One hop</text>'
                 f'<text x="{x_edge+65}" y="{y0+eh/2+50}" text-anchor="middle" font-size="13" fill="rgba(255,255,255,.85)">Kept forever</text>')
    for i, (o, n) in enumerate(zip(olds, news)):
        y = y0 + i * gap
        cy = y + bh / 2
        parts.append(f'<rect x="{x_old}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="rgba(255,255,255,.08)" stroke="rgba(255,255,255,.35)"/>'
                     f'<text x="{x_old+16}" y="{cy+5}" font-size="15" fill="#fff">{o}</text>'
                     f'<line x1="{x_old+bw}" x2="{x_edge}" y1="{cy}" y2="{cy}" stroke="{SKY}" stroke-width="2" class="flow-dash"/>'
                     f'<line x1="{x_edge+130}" x2="{x_new-4}" y1="{cy}" y2="{cy}" stroke="{SKY}" stroke-width="2" class="flow-dash" marker-end="url(#a2)"/>'
                     f'<rect x="{x_new}" y="{y}" width="320" height="{bh}" rx="8" fill="#fff"/>'
                     f'<text x="{x_new+16}" y="{cy+5}" font-size="15" font-weight="{700 if i == 0 else 400}" fill="{NAVY}">{esc(n)}</text>')
    # ashford
    ay = y0 + gap * 2
    by = y0 + eh - 6
    parts.append(f'<rect x="20" y="{ay}" width="180" height="{bh}" rx="8" fill="rgba(255,255,255,.08)" stroke="rgba(255,255,255,.35)"/>'
                 f'<text x="36" y="{ay+bh/2+5}" font-size="15" fill="#fff">ashford.edu/*</text>'
                 f'<text x="20" y="{ay-50}" font-size="13" fill="rgba(255,255,255,.6)">Renamed to UAGC in 2020</text>'
                 # wrong path (two hops)
                 f'<path d="M200 {ay+12} L{x_old-6} {y0+bh/2+gap*1+10}" stroke="#FF8A9A" stroke-width="2" stroke-dasharray="3 5" fill="none" marker-end="url(#a3)"/>'
                 f'<g transform="translate({(200+x_old)/2-2},{(ay+12+y0+bh/2+gap+10)/2})"><circle r="11" fill="{NAVY}" stroke="#FF8A9A" stroke-width="2"/><path d="M-5 -5L5 5M5 -5L-5 5" stroke="#FF8A9A" stroke-width="2.5"/></g>'
                 f'<text x="20" y="{ay-30}" font-size="12.5" fill="#FF8A9A">Today: ashford → uagc.</text>'
                 f'<text x="20" y="{ay-12}" font-size="12.5" fill="#FF8A9A">Left alone: two hops.</text>'
                 # right path (flattened)
                 f'<path d="M110 {ay+bh} L110 {by+34} L{x_edge+65} {by+34} L{x_edge+65} {by+8}" stroke="{SKY}" stroke-width="2" fill="none" class="flow-dash" marker-end="url(#a2)"/>'
                 f'<text x="{(110+x_edge+65)/2}" y="{by+58}" text-anchor="middle" font-size="14" fill="#fff"><tspan font-weight="700">Flatten the chain:</tspan> ashford.edu points straight at the final URL</text>')
    svg = f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Redirect architecture: every uagc.edu host and the legacy ashford.edu domain redirect in one hop, through a server or CDN layer, to its equivalent new host" class="svg-t">{"".join(parts)}</svg>'
    rules = [("1", "One hop", "Every old URL goes straight to its final destination, which returns 200, is indexable and is self-canonical."),
             ("=", "Like for like", "Each page maps to its exact equivalent. Mass redirects to the homepage read as soft 404s and the equity is lost."),
             ("/", "Keep the paths", "Mirror the path on the new host. Path-preserving rules are simpler, safer and easy to roll back."),
             ("∞", "Keep them forever", "Wikipedia, Forbes and partner links will point at uagc.edu for years. Keep both domains registered and redirecting."),
             ("?", "Carry the parameters", "Preserve query strings that change content, pass UTMs through and drop session IDs."),
             ("⇄", "Host to host for logins", "Portals redirect hostname to hostname, tested with SSO. Students bookmark them; they are 34% of organic traffic.")]
    rgrid = "".join(f'<div class="rule"><span class="ico" aria-hidden="true">{i}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, t, d in rules)
    body = f'<div class="scroll-x rv">{svg}</div><p class="src rv">New hostnames are placeholders from sections 3 and 6 of the plan; the University sets the real ones.</p><div class="rules rv" style="margin-top:40px">{rgrid}</div>'
    return k.chapter("redirects", "04", "Redirect architecture", "Every host. One hop. Forever.",
                     "The whole migration rests on one layer: server-side 301s that send each old URL directly to its equivalent on the new host.", body, tone="dark", split=True)


def ch_keepdrop():
    sig = [("Organic traffic", "100+ clicks a month or a top 500 page scores 2."), ("Rankings and links", "10+ referring domains or a top 10 non-brand ranking scores 2."),
           ("Conversion role", "Program, tuition, admissions, apply and RFI pages score 2."), ("AI and entity value", "Pages that define the institution or get cited in AI answers score 2."),
           ("Still valid", "Live programs and accurate content score 2. Retired or duplicate scores 0.")]
    sigs = "".join(f'<div class="sig"><div class="pts" aria-hidden="true"><i></i><i></i></div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in sig)
    rungs = [("r-protect", "Keep", "Protect", "Move 1:1, unchanged on cutover day. Hand-mapped and hand-tested.", "7+ points, or a live conversion page"),
             ("r-keep", "Keep", "Keep", "Move 1:1 by rule, spot-tested.", "4 to 6 points"),
             ("r-fix", "Keep", "Keep, fix later", "Move 1:1, then refresh, merge or retire from T+8 weeks.", "2 to 3 points, or dated content"),
             ("r-301", "Drop", "Drop: 301", "Remove the page and 301 it to the nearest equivalent.", "Retired, duplicate or ended, but has traffic, links or indexing"),
             ("r-410", "Drop", "Drop: 410", "Return 410 Gone. The exception, not the rule.", "No clicks, no links, no equivalent, and signed off")]
    ladder = "".join(f'<div class="rung {c}"><span class="k">{kk}</span><h3>{esc(t)}</h3><p>{esc(d)}</p><span class="rule-s">{esc(r)}</span></div>' for c, kk, t, d, r in rungs)
    groups = [  # (name, urls, decision class, text color)
        ("Homepage and degree hubs", "6 URLs", "protect"), ("Live program pages", "58 URLs", "protect"), ("Tuition, aid, admissions, accreditation", "~40 URLs", "protect"),
        ("Student and app hosts", "8 hosts", "protect"), ("Top blog posts", "~25 URLs", "protect"), ("Top Writing Center guides", "~30 URLs", "protect"),
        ("Other blog posts with traffic or links", "~175 URLs", "keep"), ("Other Writing Center guides", "~120 URLs", "keep"), ("Equella PDFs with traffic or links", "~60 files", "keep"),
        ("Constitution study pages", "~10 URLs", "keep"), ("About, leadership, faculty, press", "~150 URLs", "keep"), ("Active partnerships", "~80 URLs", "keep"),
        ("Recurring events", "~20 URLs", "keep"),
        ("Noindexed or blocked pages", "~260 URLs · review one by one", "fix"),
        ("Blog posts with no clicks and no links", "~150 to 200 URLs", "d301"), ("Retired and archived programs", "~15 URLs", "d301"), ("-v2 duplicate program URLs", "~30 URLs", "d301"),
        ("Old specialization and emphasis pages", "~40 URLs", "d301"), ("Legacy brand hosts and paths", "~15 + hosts", "d301"),
        ("Internal search, filter, staging, print", "Not migrated", "d410"),
    ]
    style = {"protect": (NAVY, "#fff"), "keep": (BLUE, "#fff"), "fix": (SKY, NAVY), "d301": (TAN, "#111"), "d410": (RED, "#fff")}
    tiles = "".join(f'<div class="tile" style="background:{style[d][0]};color:{style[d][1]}"><b>{esc(n)}</b><span>{esc(u)}</span></div>' for n, u, d in groups)
    leg = k.legend([("Protect", NAVY), ("Keep", BLUE), ("Review, then keep or drop", SKY), ("Drop: 301", TAN), ("Drop: 410", RED)])
    body = f"""<h3 class="rv" style="margin-bottom:16px">Step 1. Score every URL on five signals, 0 to 2 points each</h3>
<div class="signals rv">{sigs}</div>
<h3 class="rv" style="margin-bottom:16px">Step 2. The score sorts it into one of five decisions</h3>
<div class="ladder rv">{ladder}</div>
<h3 class="rv" style="margin:48px 0 16px">Step 3. Where each page group lands</h3>
<div class="rv">{leg}<div class="wall">{tiles}</div>
<p class="src">Counts are approximate (December 7, 2026 crawl of 2,246 URLs on www, plus Semrush for other hosts). Always kept, whatever the score: compliance and consumer disclosures, accreditation and state authorization pages, student services and teach-out pages.</p></div>
<div class="grid2 rv" style="margin-top:40px">
  <div class="card"><h3>Prune early, not on cutover day</h3><p style="margin:0">Drop and merge on uagc.edu at least 8 weeks before cutover, so any dip from pruning is measured on its own and launch day is a pure 1:1 move.</p></div>
  <div class="card"><h3>A retired program isn't a reason to drop a post</h3><p style="margin:0">If a blog post ranks on its topic, the URL stays and only its content and call to action change. The "PhD vs doctorate" post (about 27,700 visits) is the clearest example.</p></div>
</div>"""
    return k.chapter("keepdrop", "05", "Pages to keep and drop", "Travel light. Lose nothing that counts.",
                     "The move is the cheapest moment to stop carrying dead weight, and the easiest moment to throw away equity by accident. Every URL gets a score and a decision before it gets a redirect.", body, tone="gray", split=True)


def ch_timeline():
    W, H, ml, top, row = 1100, 510, 20, 70, 38
    def X(wk):  # piecewise: 26 weeks before launch = 540px, 52 weeks after = 500px
        return ml + (wk + 26) / 26 * 540 if wk <= 0 else ml + 540 + wk / 52 * 500
    phases = [("Decide", -26, -24, NAVY), ("Inventory and benchmark", -24, -16, NAVY), ("Fix and map", -16, -8, NAVY),
              ("Build and test", -8, -2, NAVY), ("Pre-launch", -2, 0, NAVY), ("Stabilize", 1, 12, BLUE),
              ("Consolidate (only if option B)", 8, 20, None), ("Endorsed interim: \"provided by UAGC\"", -8, 26, SKY),
              ("Official name, \"formerly UAGC\" bridge", 26, 52, RIVER)]
    parts = []
    for wk, lab in ((-26, "T−26 wks"), (-16, "T−16"), (-8, "T−8"), (0, ""), (12, "T+12 wks"), (26, "T+6 months"), (52, "T+12 months")):
        parts.append(f'<line x1="{X(wk):.1f}" x2="{X(wk):.1f}" y1="{top-14}" y2="{H-60}" stroke="{LINE}"/>'
                     f'<text x="{X(wk):.1f}" y="{top-22}" text-anchor="middle" font-size="13" fill="{GRAY}">{lab}</text>')
    for i, (lab, a, b, col) in enumerate(phases):
        y = top + i * row
        x1, x2 = X(a), X(b)
        w = max(x2 - x1, 10)
        if col:
            parts.append(f'<rect class="g" x="{x1:.1f}" y="{y}" width="{w:.1f}" height="26" rx="6" fill="{col}"/>')
        else:
            parts.append(f'<rect x="{x1:.1f}" y="{y}" width="{w:.1f}" height="26" rx="6" fill="#fff" stroke="{GRAY}" stroke-dasharray="5 4"/>')
        left = a < 0 and x1 > 220
        tx, anchor = (x1 - 8, "end") if left else (x2 + 8, "start")
        if b >= 52:
            tx, anchor = x1 - 14, "end"
        if b == 26:
            tx, anchor = x1 - 8, "end"
        parts.append(f'<text x="{tx:.1f}" y="{y+18}" text-anchor="{anchor}" font-size="15" font-weight="600" fill="{NAVY}">{esc(lab)}</text>')
    lx = X(0)
    parts.append(f'<line x1="{lx}" x2="{lx}" y1="{top-40}" y2="{H-60}" stroke="{RED}" stroke-width="3"/>'
                 f'<rect x="{lx-52}" y="{top-66}" width="104" height="30" rx="15" fill="{RED}"/><text x="{lx}" y="{top-46}" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">Launch · T−0</text>'
                 f'<circle cx="{lx}" cy="{top+5*row-8}" r="7" fill="{RED}" class="pulse"/>')
    gy = top + 8 * row - 6
    parts.append(f'<path d="M{X(26):.1f} {gy-12} l12 12 l-12 12 l-12 -12 z" fill="{RED}" stroke="#fff" stroke-width="2"/>'
                 f'<text x="{X(26):.1f}" y="{gy+62}" text-anchor="middle" font-size="13" font-weight="700" fill="{RED}">Gate: accreditors and the Department of Education approve</text>'
                 f'<text x="{X(26):.1f}" y="{gy+78}" text-anchor="middle" font-size="12" fill="{GRAY}">Date unknown. It can land before or after launch.</text>')
    by = H - 48
    parts.append(f'<rect x="{X(0):.1f}" y="{by}" width="{X(26)-X(0):.1f}" height="18" rx="9" fill="{SKY}"/>'
                 f'<text x="{X(0)+10:.1f}" y="{by+13}" font-size="12" font-weight="700" fill="{NAVY}">Change of Address: 180 days</text>'
                 f'<rect x="{X(0):.1f}" y="{by+24}" width="{X(52)-X(0):.1f}" height="18" rx="9" fill="{TAN}"/>'
                 f'<text x="{X(0)+10:.1f}" y="{by+37}" font-size="12" font-weight="700" fill="#111">Monitoring: daily for 2 weeks, weekly to month 3, monthly to month 12</text>')
    svg = f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Migration timeline from 26 weeks before launch to 12 months after" class="svg-t bar-grow">{"".join(parts)}</svg>'
    table = k.data_table(["Phase", "When", "Key work"], [
        ("0. Decide", "T-26 to T-24 weeks", "Destination, final name, hostnames, owners, launch window"),
        ("1. Inventory and benchmark", "T-24 to T-16", "Full crawl, URL inventory, benchmark snapshot, AI baseline"),
        ("2. Fix and map", "T-16 to T-8", "Apply keep and drop decisions, fix chains and 404s, flatten the Ashford chain, build redirect maps"),
        ("3. Build and test", "T-8 to T-2", "Staging, schema, internal links, sitemaps, redirect tests to 100% of P1 and P2"),
        ("4. Pre-launch", "T-2 to T-0", "Content freeze, verify Search Console and Bing, press and outreach ready"),
        ("5. Launch", "T-0", "Launch sequence and 72-hour war room"),
        ("6. Stabilize", "T+1 to T+12 weeks", "Daily then weekly monitoring, fix 404s, entity and listing updates"),
        ("7. Consolidate (if option B)", "T+8 to T+20 weeks", "Merge overlapping program and blog content"),
        ("8a. Endorsed interim", "Public naming until approval", "\"[Pathway], provided by UAGC\"; legal name unchanged in schema, disclosures and listings"),
        ("8b. Official name change", "On accreditor and Department of Education approval", "Switch titles and schema, start the \"formerly UAGC\" bridge, run the entity updates"),
        ("8c. Transition brand", "6 to 12 months after 8b", "Drop \"formerly UAGC\" as old-name demand falls; keep redirects permanently")], "Show the phases as a table")
    body = f'<div class="panel rv"><div class="gantt-wrap">{svg}</div><p class="src">The scale changes at launch: 26 weeks before on the left, 12 months after on the right.</p>{table}</div>'
    return k.chapter("timeline", "06", "Timeline", "Six months to cutover. Twelve to settle.",
                     "About 26 weeks from the destination decision to launch day, then a year of monitoring. The name change runs on its own clock, set by accreditors and the Department of Education.", body, split=True)


def ch_dip():
    W, H, ml, mr, mt, mb = 1000, 380, 60, 40, 30, 50
    pw, ph = W - ml - mr, H - mt - mb
    X = lambda m: ml + pw * (m + 3) / 15
    Y = lambda v: mt + ph * (1 - (v - 50) / 60)
    def curve(depth):
        pts = []
        for s in range(0, 151):
            m = -3 + s / 10
            if m < 0:
                v = 100
            elif m <= 1:
                v = 100 - depth * (0.5 - 0.5 * math.cos(math.pi * m))
            elif m <= 3:
                v = 100 - depth
            elif m <= 6:
                v = 100 - depth * (0.5 + 0.5 * math.cos(math.pi * (m - 3) / 3))
            else:
                v = 100
            pts.append((X(m), Y(v)))
        return pts
    up, lo = curve(10), curve(30)
    band = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in up) + " L" + " L".join(f"{x:.1f} {y:.1f}" for x, y in reversed(lo)) + " Z"
    mid = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in curve(20))
    grid = "".join(f'<line x1="{ml}" x2="{ml+pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{LINE}"/><text x="{ml-10}" y="{Y(v)+5:.1f}" text-anchor="end" font-size="13" fill="{GRAY}">{lab}</text>'
                   for v, lab in ((100, "Baseline"), (90, "−10%"), (80, "−20%"), (70, "−30%"), (60, "−40%")))
    xl = "".join(f'<text x="{X(m):.1f}" y="{H-18}" text-anchor="middle" font-size="13" fill="{GRAY}">{"Cutover" if m == 0 else ("Month " + str(m) if m > 0 else "")}</text>' for m in (0, 2, 4, 6, 9, 12))
    svg = f"""<svg viewBox="0 0 {W} {H}" role="img" aria-label="Illustrative planning range: non-brand organic traffic dips 10 to 30 percent for 2 to 4 months after cutover and recovers by month 6" class="svg-t draw">
  {grid}{xl}
  <rect x="{X(0):.1f}" y="{mt}" width="{X(4)-X(0):.1f}" height="{ph}" fill="{RED}" opacity=".05"/>
  <path d="{band}" fill="{BLUE}" opacity=".22"/>
  <path class="ln" d="{mid}" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>
  <line x1="{X(0):.1f}" x2="{X(0):.1f}" y1="{mt}" y2="{mt+ph}" stroke="{RED}" stroke-width="2"/>
  <line x1="{X(6):.1f}" x2="{X(6):.1f}" y1="{mt}" y2="{mt+ph}" stroke="{RIVER}" stroke-width="2" stroke-dasharray="5 5"/>
  <text x="{X(6)+8:.1f}" y="{mt+16}" font-size="14" font-weight="700" fill="{RIVER}">Recovered by month 6</text>
  <text x="{X(6)+8:.1f}" y="{mt+34}" font-size="13" fill="{GRAY}">if redirects are clean</text>
  <text x="{X(2):.1f}" y="{Y(66):.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="{NAVY}">Planning range: −10% to −30%</text>
  <text x="{X(2):.1f}" y="{Y(66)+18:.1f}" text-anchor="middle" font-size="13" fill="{GRAY}">for 2 to 4 months</text>
</svg>"""
    body = f"""<div class="panel rv"><div class="scroll-x">{svg}</div><p class="src">Illustrative shape drawn from the plan's planning range (section 0). It is not a forecast, and the real baseline is a falling trend, not a flat line.</p></div>
<div class="grid2 rv" style="margin-top:32px">
  <div class="card"><span class="chip blue">Non-brand traffic</span><h3 style="margin-top:12px">Dips, then comes back</h3><p style="margin:0">Blog, Writing Center and program rankings transfer through the redirects. Expect turbulence for a few months, then recovery to the pre-move trend.</p></div>
  <div class="card"><span class="chip red">Old-name brand traffic</span><h3 style="margin-top:12px">Fades for good</h3><p style="margin:0">Searches for "uagc" will decline as the name retires. The goal isn't to keep that traffic. It is to have the new brand capture the same intent.</p></div>
</div>"""
    return k.chapter("impact", "07", "Expected impact", "Plan for a dip. Then a recovery.",
                     "Even a clean migration costs some traffic for a while. Knowing the range in advance is what keeps a normal dip from being read as a failure.", body, tone="gray", split=True)


def ch_launch():
    steps = [("Freeze content", "On uagc.edu, 1 to 2 weeks before."), ("Verify properties", "Old and new, every variant, in Search Console and Bing."),
             ("Deploy the new site", "Remove staging blocks; check robots.txt and noindex."), ("Turn on redirects", "Host by host, starting with www."),
             ("Crawl the old URL list", "Against production, within the first hour."), ("Submit Change of Address", "For every uagc.edu host, plus Bing Site Move."),
             ("Submit sitemaps", "New URLs on the new property; old URLs on the old one."), ("Update what you control", "Ad final URLs, email templates, social bios, business profiles."),
             ("Publish the press release", "And update the bridge page on arizona.edu."), ("Run the war room", "72 hours on 404s, 5xx, redirect errors and conversions.")]
    lis = "".join(f'<li class="{"hot" if i == 9 else ""}"><b>{esc(t)}</b><span>{esc(d)}</span></li>' for i, (t, d) in enumerate(steps))
    body = f"""<ol class="launch rv">{lis}</ol>
<div class="grid3 rv" style="margin-top:24px">
  <div class="card"><h3>Pick a quiet window</h3><p style="margin:0">Avoid enrollment start-date peaks and term starts, so the dip doesn't land on the busiest weeks.</p></div>
  <div class="card"><h3>Don't stack changes</h3><p style="margin:0">Never change domain, templates, URL structure and brand on the same day if it can be avoided. Move 1:1 first; redesign later.</p></div>
  <div class="card"><h3>Keep email alive</h3><p style="margin:0">uagc.edu mail records stay until the student and staff mail transition is done. The website move must not break email.</p></div>
</div>"""
    return k.chapter("launch", "08", "Launch day", "Ten steps, then 72 hours on watch",
                     "Cutover is a sequence, not a switch. Each step has to pass before the next one starts.", body, tone="dark", split=True)


def ch_naming():
    states = [
        ("Today", "navy", "www.uagc.edu › online-degrees › masters", "Online MBA | UAGC",
         "Earn your MBA online at the University of Arizona Global Campus.", "University of Arizona Global Campus", "University of Arizona Global Campus"),
        ("Step 1 · Endorsed interim", "red", "Old or new domain, whichever is live", "Online MBA: [Pathway], provided by UAGC",
         "[Pathway] is provided by the University of Arizona Global Campus (UAGC). Graduates earn a degree from the University of Arizona Global Campus.",
         "University of Arizona Global Campus (unchanged)", "University of Arizona Global Campus"),
        ("Step 2 · Official name change", "river", "global.arizona.edu › online-degrees › masters", "Online MBA | [New name] (formerly UAGC)",
         "UAGC is now [New name], part of the University of Arizona.", "[New name]; UAGC and Ashford become alternate names", "[New name]"),
    ]
    cards = []
    for i, (lab, tone, url, title, desc, legal, degree) in enumerate(states):
        cards.append(f"""<div class="serp{' now' if i == 1 else ''}"><span class="chip {tone}">{esc(lab)}</span>
  <div class="snip"><span class="u">{esc(url)}</span><span class="t">{esc(title)}</span><span class="d">{esc(desc)}</span></div>
  <dl><dt>Legal name in schema and disclosures</dt><dd>{esc(legal)}</dd><dt>Degree is from</dt><dd>{esc(degree)}</dd></dl></div>""")
        if i == 0:
            cards.append('<div class="gate"><span aria-hidden="true">→</span><b>New offer names go public</b></div>')
        if i == 1:
            cards.append('<div class="gate hard"><span aria-hidden="true">◆</span><b>Accreditors and the Department of Education approve</b><i>Date unknown</i></div>')
    rules = [("Say who grants the degree", "One Compliance-approved line near the top of every pathway and program page, reused by every template."),
             ("Never imply a University of Arizona degree", "Titles, descriptions, ads and schema must not let a pathway read as a degree from the University of Arizona itself."),
             ("Keep \"UAGC\" indexable", "The endorsement keeps the name in titles and copy, which protects the 62% of top-query clicks that are branded."),
             ("Hold the entity rename", "Wikidata, Wikipedia, directories and business profiles follow the legal name. They change at step 2, not at cutover."),
             ("Build one name switch", "The name pattern is a single template setting, so step 2 is one change and both dates get annotated."),
             ("Track both names", "Add pathway names and the degree-granting line to brand-fact and AI-visibility monitoring from day one.")]
    rg = "".join(f'<div class="card"><h3>{esc(t)}</h3><p style="margin:0;font-size:15px;line-height:23px">{esc(d)}</p></div>' for t, d in rules)
    body = f"""<div class="serps rv">{"".join(cards)}</div>
<p class="src rv">Search-result mockups to show the naming pattern. Pathway and new names are placeholders, and the endorsement wording needs Compliance approval. Source: University guidance to the rebrand project, December 2026 (section 9.0 of the plan).</p>
<div class="grid2 rv" style="margin-top:40px;align-items:center">
  <p class="quote">The domain can move before the name does. <em>The legal name can't move early.</em></p>
  <div><h3>What this does to the SEO plan</h3><p>The domain cutover and the name change are now two separate events. If cutover comes first, the new host launches in step 1 wording. The upside: while "UAGC" stays in the endorsement, old-name searches keep finding a matching page, so the brand cliff becomes a slope.</p></div>
</div>
<div class="grid3 rv" style="margin-top:32px">{rg}</div>"""
    return k.chapter("naming", "09", "Interim naming", "The name changes in two steps",
                     "UAGC has to keep its legal name until accreditors and the Department of Education approve the change. Until then the new offer is endorsed, not renamed: \"provided by UAGC\".", body, split=True)


def ch_entity():
    nodes = [("Wikidata", "Official site, new label, former names"), ("Wikipedia", "Sourced edit request on the Talk page"), ("Knowledge Panel", "Claim it once sources agree"),
             ("Business profiles", "Google, Apple, Bing, Yelp, BBB"), ("Directories", "IPEDS, Scorecard, US News, Niche"), ("AI answer engines", "ChatGPT, Gemini, Perplexity, Copilot"),
             ("Schema", "alternateName: UAGC and Ashford"), ("Press release", "A citable source on news.arizona.edu"), ("Bridge page", "arizona.edu/uagc links to the new home"),
             ("Social profiles", "Names, handles and bio links")]
    W, H, cx, cy, rx, ry = 1100, 620, 550, 310, 400, 230
    parts = [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{LINE}" stroke-dasharray="3 7"/>',
             f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*.55:.0f}" ry="{ry*.55:.0f}" fill="none" stroke="{LINE}" stroke-dasharray="3 7"/>']
    for i, (n, d) in enumerate(nodes):
        a = -math.pi / 2 + i * 2 * math.pi / len(nodes)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{BLUE}" stroke-width="1.5" class="flow-dash"/>')
        wait = n not in ("Bridge page", "AI answer engines", "Press release")
        parts.append(f'<g><rect x="{x-116:.1f}" y="{y-30:.1f}" width="232" height="60" rx="10" fill="#fff" stroke="{RED if wait else NAVY}" stroke-width="{2 if wait else 1.5}"{' stroke-dasharray="6 4"' if wait else ""}/>'
                     f'<text x="{x:.1f}" y="{y-5:.1f}" text-anchor="middle" font-size="16" font-weight="700" fill="{NAVY}">{esc(n)}</text>'
                     f'<text x="{x:.1f}" y="{y+15:.1f}" text-anchor="middle" font-size="11.5" fill="{GRAY}">{esc(d)}</text></g>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="104" fill="{RED}" opacity=".12"/><circle cx="{cx}" cy="{cy}" r="86" fill="{RED}"/>'
                 f'<text x="{cx}" y="{cy-10}" text-anchor="middle" font-size="22" font-weight="800" fill="#fff">[New name]</text>'
                 f'<text x="{cx}" y="{cy+12}" text-anchor="middle" font-size="13" fill="#fff">formerly UAGC,</text>'
                 f'<text x="{cx}" y="{cy+30}" text-anchor="middle" font-size="13" fill="#fff">formerly Ashford</text>')
    svg = f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Ten sources that must agree on the new name: Wikidata, Wikipedia, Knowledge Panel, business profiles, directories, AI answer engines, schema, press release, bridge page and social profiles" class="svg-t">{"".join(parts)}</svg>'
    body = f"""<div class="rv">{k.legend([("Dashed red outline: rename only after the official name change", RED), ("Solid outline: update during the endorsed interim", NAVY)])}</div><div class="const scroll-x rv">{svg}</div>
<div class="grid3 rv" style="margin-top:32px">
  <div class="card"><h3>Bridge for 6 to 12 months</h3><p style="margin:0">From the official name change: "UAGC is now [new name], part of the University of Arizona" on page, in titles and in structured data, with a permanent name-change page.</p></div>
  <div class="card"><h3>Answer the old-name questions</h3><p style="margin:0">"Is UAGC still accredited?" "Is my UAGC degree still valid?" Keep those on the new site so it ranks for the retiring name.</p></div>
  <div class="card"><h3>Hold the branded results</h3><p style="margin:0">Bid on the old name during the bridge so the new site owns the branded results page while organic catches up.</p></div>
</div>"""
    return k.chapter("entity", "10", "Brand and entity", "Redirects move URLs. The name moves separately.",
                     "Search engines and AI assistants hold a picture of what UAGC is. That picture is built from sources the redirects never touch, and each one has to be updated by hand.", body, tone="gray", split=True)


def ch_monitor():
    trip = [("5xx errors", "> 0.5%", "on old or new hosts"), ("Organic clicks", "> 30% below", "the trend-adjusted baseline for 2+ weeks"), ("P1 keywords", "> 10 positions", "lost after week 4"),
            ("Organic conversions", "> 20% down", "after week 2"), ("New-host indexing", "Flat", "after 2 weeks")]
    trips = "".join(f'<div class="card" style="border-top:6px solid {RED}"><p style="font-size:13px;letter-spacing:1px;text-transform:uppercase;font-weight:700;color:{GRAY};margin:0">{esc(a)}</p>'
                    f'<p class="quote" style="font-size:36px;margin:6px 0">{esc(b)}</p><p style="font-size:14px;line-height:20px;margin:0;color:{GRAY}">{esc(c)}</p></div>' for a, b, c in trip)
    cad = f"""<svg viewBox="0 0 1100 120" role="img" aria-label="Monitoring cadence: daily for 2 weeks, weekly to month 3, monthly to month 12" class="svg-t">
  <rect x="0" y="30" width="150" height="56" rx="8" fill="{RED}"/><text x="75" y="55" text-anchor="middle" font-size="18" font-weight="800" fill="#fff">DAILY</text><text x="75" y="74" text-anchor="middle" font-size="13" fill="#fff">Weeks 1 to 2</text>
  <rect x="158" y="30" width="330" height="56" rx="8" fill="{BLUE}"/><text x="323" y="55" text-anchor="middle" font-size="18" font-weight="800" fill="#fff">WEEKLY</text><text x="323" y="74" text-anchor="middle" font-size="13" fill="#fff">To month 3</text>
  <rect x="496" y="30" width="604" height="56" rx="8" fill="{NAVY}"/><text x="798" y="55" text-anchor="middle" font-size="18" font-weight="800" fill="#fff">MONTHLY</text><text x="798" y="74" text-anchor="middle" font-size="13" fill="#fff">To month 12</text>
  <text x="0" y="110" font-size="13" fill="{GRAY}">Launch</text><text x="1100" y="110" text-anchor="end" font-size="13" fill="{GRAY}">12 months after launch</text>
</svg>"""
    roll = [("Before Change of Address", "Remove the redirects and restore uagc.edu. No lasting effect.", "navy", "Clean undo"),
            ("Within 180 days", "Reverse the redirects and cancel the move in Search Console. Expect several weeks of turbulence.", "warn", "Costly undo"),
            ("One host at a time", "Because redirects are host by host and path-preserving, a broken host can roll back on its own.", "blue", "Partial undo")]
    rolls = "".join(f'<div class="card"><span class="chip {c}">{esc(tag)}</span><h3 style="margin-top:12px">{esc(t)}</h3><p style="margin:0">{esc(d)}</p></div>' for t, d, c, tag in roll)
    body = f"""<div class="scroll-x rv">{cad}</div>
<h3 class="rv" style="margin:40px 0 16px">Tripwires: what triggers action</h3>
<div class="rv" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:16px">{trips}</div>
<h3 class="rv" style="margin:48px 0 16px">Three ways back</h3>
<div class="grid3 rv">{rolls}</div>
<p class="src rv">Decide in advance who can trigger a rollback and which thresholds qualify, for example conversions down more than 50% for 72 hours with redirect errors confirmed.</p>"""
    return k.chapter("monitor", "11", "Monitoring and rollback", "Watch closely. Know the way back.",
                     "Old and new properties are reported together for a year, against a trend-adjusted baseline, with thresholds agreed before launch.", body, split=True)


def ch_risks():
    risks = {
        "High": [("Subdomains left out of the redirect plan", "About half of organic traffic lost"), ("Redirect chains through ashford.edu", "Slower equity transfer, wasted crawl"),
                 ("Old-name demand collapses before the new name lands", "Branded leads drop"), ("Knowledge panel and AI answers keep the old name", "Confusion and lost trust"),
                 ("Migration blamed for the existing decline", "Wrong decisions"), ("Cannibalization with Arizona Online (option B)", "Both sites rank worse"),
                 ("Pathway pages read as a University of Arizona degree", "Misrepresentation risk; AI answers repeat it"), ("Two rounds of title and schema changes", "Ranking turbulence twice")],
        "Medium": [("Mass redirects to the homepage", "Lost rankings through soft 404s"), ("Launch during an enrollment peak", "Revenue hit during the dip"),
                   ("SSO and portal deep links break", "Student support load"), ("Compliance disclosures wrong after the rebrand", "Regulatory risk"),
                   ("Entity sources renamed before approval", "Conflicting facts in the Knowledge Panel and AI answers")],
        "Low": [("Redirects removed or a domain lapses", "Permanent loss of link equity")],
    }
    col = {"High": RED, "Medium": BLUE, "Low": SILVER}
    cols = "".join(
        f'<div><p class="disp" style="font-size:32px;line-height:1;color:{col[lv]};margin:0 0 4px">{lv} likelihood</p>'
        f'<p style="font-size:13px;color:{GRAY};margin:0 0 14px">{len(rs)} risk{"s" if len(rs) > 1 else ""}</p>' +
        "".join(f'<div class="card" style="border-left:6px solid {col[lv]};padding:14px 16px;margin-bottom:10px"><b style="display:block;font-size:15px;line-height:21px;color:{NAVY}">{esc(r)}</b>'
                f'<span style="font-size:14px;line-height:20px;color:{GRAY}">{esc(i)}</span></div>' for r, i in rs) + "</div>"
        for lv, rs in risks.items())
    body = f'<div class="grid3 rv" style="align-items:start">{cols}</div>'
    return k.chapter("risks", "12", "Risk register", "Fourteen ways this goes wrong",
                     "Most of the high-likelihood risks aren't technical. They are about scope, naming and how the results get read.", body, tone="gray", split=True)


def ch_questions():
    qs = ["Confirm the destination. A merge or a subfolder changes the redirect, keep-and-drop, consolidation and launch sections.",
          "What is the final brand name, and does \"Global Campus\" survive in any form?",
          "What is the target launch window, and is there a hard date (accreditation, catalog year, contract end)?",
          "Who owns the student portals, Writing Center and Equella, and are they moving at the same time?",
          "Does UAGC remain a separately accredited institution after the rebrand?",
          "Who in University of Arizona IT controls DNS and redirect infrastructure for arizona.edu subdomains?",
          "Which programs, specializations and emphases are live in the 2026–27 catalog, and where does each retired one go?",
          "Which pages must stay for compliance, and is there content Legal wants removed?",
          "When do accreditors and the Department of Education expect to approve the name change, and does cutover wait for it?",
          "What are the pathway names and the approved endorsement wording, and who signs off the degree-granting line?"]
    body = '<ol class="qs rv">' + "".join(f"<li>{esc(q)}</li>" for q in qs) + "</ol>"
    return k.chapter("questions", "13", "Open questions", "Ten decisions that unblock the plan",
                     "These sit with Omar and leadership. The first one sets the shape of everything else.", body, split=True)


def build():
    chapters = [ch_stake(), ch_iceberg(), ch_destination(), ch_architecture(), ch_keepdrop(), ch_timeline(), ch_dip(),
                ch_launch(), ch_naming(), ch_entity(), ch_monitor(), ch_risks(), ch_questions()]
    return k.shell("Domain Migration SEO Plan: Visual Edition",
                   "A visual walkthrough of the plan to move uagc.edu to the University of Arizona brand without losing search equity.",
                   hero(), chapters, "UAGC-Domain-Migration-SEO-Plan.html", "Read the full plan", MD,
                   "UAGC-Strategy-2027-Visual.html", "2027 strategy")
