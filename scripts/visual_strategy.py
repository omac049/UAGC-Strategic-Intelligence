"""Visual edition of UAGC-Strategy-2027.md.

Every figure comes from that markdown file. Public repo: Search Console clicks, Semrush
estimates, percentages and AI-visibility shares only; no lead, enrollment or RFI counts.
"""
import math
import visual_kit as k
from visual_kit import RED, BLUE, SKY, RIVER, NAVY, TAN, GRAY, NAVY_DARK, LINE, SILVER, esc

OUT = "UAGC-Strategy-2027-Visual.html"
MD = "UAGC-Strategy-2027.md"

MONTHS = ["Aug 2025", "Sep 2025", "Oct 2025", "Nov 2025", "Dec 2025", "Jan 2026", "Feb 2026", "Mar 2026",
          "Apr 2026", "May 2026", "Jun 2026", "Jul 2026", "Aug 2026", "Sep 2026", "Oct 2026", "Nov 2026"]
BRAND = [69224, 67331, 65762, 54543, 53857, 65698, 58208, 62265, 58192, 64253, 56407, 59959, 61184, 57545, 56683, 53659]
NON_BRAND = [30611, 50805, 31013, 34665, 27998, 24999, 25860, 31464, 33746, 24761, 16989, 15984, 12387, 20358, 19415, 18673]


def hero():
    qs = [("Q1", "Fix, measure, decide", NAVY, "#fff"), ("Q2", "Build for the new brand", BLUE, "#fff"),
          ("Q3", "Migrate", RED, "#fff"), ("Q4", "Recover and grow", SKY, NAVY)]
    parts = []
    for i, (q, t, fill, fg) in enumerate(qs):
        x = i * 272
        stroke = ' stroke="rgba(255,255,255,.5)"' if i == 0 else ""
        parts.append(f'<path d="M{x} 0 H{x+250} L{x+282} 50 L{x+250} 100 H{x} L{x+32} 50 Z" fill="{fill}"{stroke}/>'
                     f'<text x="{x+56}" y="44" font-size="26" font-weight="800" fill="{fg}">{q} 2027</text>'
                     f'<text x="{x+56}" y="70" font-size="15" fill="{fg}">{t}</text>')
    art = f'<svg viewBox="0 0 1100 100" role="img" aria-label="2027 in four quarters: fix, build, migrate, recover" class="svg-t">{"".join(parts)}</svg>'
    return f"""<header class="v-hero"><div class="wrap">
  <p class="v-eyebrow">University of Arizona Global Campus · Unified digital and content strategy 2027</p>
  <h1>Protect. Rebuild. <em>Migrate.</em></h1>
  <p class="dek">Organic search shrank by half while the site got better at converting. In 2027 the job is to carry what is left safely onto the Arizona brand, then grow it again.</p>
  <p class="meta"><span class="v-tag">Current</span><span>As of <b>{k.AS_OF}</b></span><span>Internal working document</span><span>Replaces the 2025 roadmap, the priority list and the 2026 proposal</span></p>
  <div class="v-hero-art scroll-x">{art}</div>
  {k.stats([
      ('−<span data-count="54" data-suf="%">54%</span>', "estimated organic traffic since July 2025", "red"),
      ('−<span data-count="52" data-suf="%">52%</span>', "non-brand search clicks, year over year", "red"),
      ('0 <small>of 36</small>', "AI answers to buyer questions that name UAGC", "red"),
      ('<span data-count="57">57</span>', "live degree programs, none with a content plan", ""),
  ])}
</div></header>"""


def ch_changed():
    rows = [("Organic traffic", "335K", "156K", 46.5, "−54%"), ("Ranking keywords", "140K", "40K", 28.6, "−72%"),
            ("Keywords in positions 1–3", "4,968", "2,314", 46.6, "−53%"), ("Keywords in positions 4–10", "10,395", "4,256", 40.9, "−59%"),
            ("/online-degrees/ traffic", "6.4K", "6.9K", 107.8, "+8%")]
    W, H, x1, x2, mt = 1000, 440, 270, 560, 60
    Y = lambda v: mt + (120 - v) / 100 * 330
    parts = [f'<line x1="{x1}" x2="{x1}" y1="{mt-10}" y2="{H-20}" stroke="{LINE}"/><line x1="{x2}" x2="{x2}" y1="{mt-10}" y2="{H-20}" stroke="{LINE}"/>'
             f'<text x="{x1}" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="{NAVY}">July 2025 = 100</text>'
             f'<text x="{x2}" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="{NAVY}">November 2026</text>']
    ys_right = {0: Y(46.5) - 16, 1: Y(28.6) + 4, 2: Y(46.6) + 8, 3: Y(40.9) + 24, 4: Y(107.8)}
    for i, (lab, a, b, idx, ch) in enumerate(rows):
        up = idx > 100
        col = BLUE if up else RED
        parts.append(f'<path class="ln" d="M{x1} {Y(100):.1f} L{x2} {Y(idx):.1f}" stroke="{col}" stroke-width="{4 if up else 3}" fill="none" stroke-linecap="round"/>'
                     f'<circle cx="{x2}" cy="{Y(idx):.1f}" r="6" fill="{col}" stroke="#fff" stroke-width="2"/>'
                     f'<text x="{x2+16}" y="{ys_right[i]+5:.1f}" font-size="15" fill="{NAVY}"><tspan font-weight="800" fill="{col}">{"▲" if up else "▼"} {ch}</tspan>  {esc(lab)} ({b})</text>')
    parts.append(f'<circle cx="{x1}" cy="{Y(100):.1f}" r="7" fill="{NAVY}" stroke="#fff" stroke-width="2"/>'
                 f'<text x="{x1-16}" y="{Y(100)+5:.1f}" text-anchor="end" font-size="15" fill="{NAVY}">Every measure, indexed to 100</text>')
    svg = f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Slope chart: four of five search measures fell 53 to 72 percent between July 2025 and November 2026; program-page traffic rose 8 percent" class="svg-t draw">{"".join(parts)}</svg>'
    table = k.data_table(["Metric (Semrush, US)", "Jul 2025", "Nov 2026", "Change"], [(l, a, b, c) for l, a, b, _, c in rows] + [("Share of keywords with an AI Overview", "59%", "93%", "")])
    peers = [("SNHU", 0.2, "+0.2%"), ("Purdue Global", -24, "−24%"), ("UAGC", -54, "−54%")]
    pb = "".join(
        f'<text x="150" y="{28+i*44}" text-anchor="end" font-size="15" font-weight="{700 if n == "UAGC" else 400}" fill="{NAVY}">{n}</text>'
        f'<rect class="g" x="160" y="{12+i*44}" width="{max(abs(v)/60*300, 3):.1f}" height="24" rx="4" fill="{RED if n == "UAGC" else SILVER}"/>'
        f'<text x="{170+max(abs(v)/60*300, 3):.1f}" y="{29+i*44}" font-size="15" font-weight="700" fill="{NAVY}">{lab}</text>' for i, (n, v, lab) in enumerate(peers))
    peer_svg = f'<svg viewBox="0 0 560 140" role="img" aria-label="Traffic change over the same period: SNHU plus 0.2 percent, Purdue Global minus 24 percent, UAGC minus 54 percent" class="svg-t bar-grow">{pb}</svg>'
    body = f"""<div class="panel rv"><div class="scroll-x">{svg}</div><p class="src">Source: Semrush US · July 2025 audit vs. November 2026 · Indexed so different measures share one scale</p>{table}</div>
<div class="grid2 rv" style="margin-top:32px;align-items:center">
  <div class="card"><h3>It isn't only AI Overviews</h3><p>Over the same period SNHU's traffic was flat and Purdue Global's fell 24%. AI answers explain part of UAGC's decline, but not all of it.</p>{peer_svg}<p class="src">Estimated organic traffic change, July 2025 to November 2026 (Semrush US)</p></div>
  <div><p class="quote">Organic search shrank. <em>It didn't grow.</em></p><p style="margin-top:20px">None of the 2025 audit's head terms ("online degrees", "online master's degrees", "business degree online") rank in the top 100 today. Most remaining traffic is the student portal, the Writing Center and a few off-audience blog posts.</p></div>
</div>"""
    return k.chapter("changed", "01", "What changed since 2025", "The plan chased clicks. Search moved the other way.",
                     "The 2025 roadmap aimed to turn visibility into clicks. Eighteen months later, four of the five core search measures are down by half or more.", body, split=True)


def ch_brand():
    W, H, ml, mr, mt, mb = 1000, 420, 56, 130, 50, 44
    pw, ph = W - ml - mr, H - mt - mb
    X = lambda i: ml + pw * i / 15
    Y = lambda v: mt + ph * (1 - v / 80000)
    def path(vs):
        return " ".join(f"{'M' if i == 0 else 'L'}{X(i):.1f} {Y(v):.1f}" for i, v in enumerate(vs))
    grid = "".join(f'<line x1="{ml}" x2="{ml+pw}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="rgba(255,255,255,.14)"/>'
                   f'<text x="{ml-10}" y="{Y(t)+5:.1f}" text-anchor="end" font-size="13" fill="rgba(255,255,255,.65)">{t//1000}K</text>' for t in (0, 20000, 40000, 60000, 80000))
    xl = "".join(f'<text x="{X(i):.1f}" y="{H-16}" text-anchor="middle" font-size="13" fill="rgba(255,255,255,.65)">{MONTHS[i]}</text>' for i in (0, 3, 6, 9, 12, 15))
    notes = "".join(
        f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{mt-8}" y2="{Y(0):.1f}" stroke="rgba(255,255,255,.45)" stroke-dasharray="4 5"/>'
        f'<text x="{X(i)+(-6 if end else 6):.1f}" y="{mt-28}" text-anchor="{"end" if end else "start"}" font-size="13" font-weight="700" fill="#fff">{a}</text>'
        f'<text x="{X(i)+(-6 if end else 6):.1f}" y="{mt-12}" text-anchor="{"end" if end else "start"}" font-size="12" fill="rgba(255,255,255,.7)">{b}</text>'
        for i, a, b, end in ((4, "Dec 2025", "Holidays + login host move", True), (8.65, "Apr 20, 2026", "Writing Center loss", False), (11.47, "Jul 15", "Second step", False)))
    dots = "".join(f'<g class="svg-tip"><circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4.5" fill="{c}" stroke="{NAVY}" stroke-width="2"/><title>{n}, {MONTHS[i]}: {v:,} clicks</title></g>'
                   for n, vs, c in (("Brand", BRAND, "#fff"), ("Non-brand", NON_BRAND, SKY)) for i, v in enumerate(vs))
    area = path(NON_BRAND) + f" L{X(15):.1f} {Y(0):.1f} L{X(0):.1f} {Y(0):.1f} Z"
    svg = f"""<svg viewBox="0 0 {W} {H}" role="img" aria-label="Monthly Search Console clicks, August 2025 to November 2026: brand clicks hold near 55 to 65 thousand while non-brand clicks fall from about 31 thousand to about 19 thousand" class="svg-t draw">
  <defs><linearGradient id="nb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKY}" stop-opacity=".35"/><stop offset="1" stop-color="{SKY}" stop-opacity="0"/></linearGradient></defs>
  {grid}{xl}{notes}<path d="{area}" fill="url(#nb)"/>
  <path class="ln" d="{path(BRAND)}" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>
  <path class="ln" d="{path(NON_BRAND)}" fill="none" stroke="{SKY}" stroke-width="3" stroke-linejoin="round"/>{dots}
  <text x="{X(15)+12:.1f}" y="{Y(BRAND[-1])-2:.1f}" font-size="15" font-weight="700" fill="#fff">Brand</text>
  <text x="{X(15)+12:.1f}" y="{Y(BRAND[-1])+16:.1f}" font-size="13" fill="rgba(255,255,255,.75)">−11% · holding</text>
  <text x="{X(15)+12:.1f}" y="{Y(NON_BRAND[-1])-2:.1f}" font-size="15" font-weight="700" fill="{SKY}">Non-brand</text>
  <text x="{X(15)+12:.1f}" y="{Y(NON_BRAND[-1])+16:.1f}" font-size="13" fill="rgba(255,255,255,.75)">−52% · falling</text>
</svg>"""
    table = k.data_table(["Month", "Brand clicks", "Non-brand clicks"], [(m, f"{b:,}", f"{n:,}") for m, b, n in zip(MONTHS, BRAND, NON_BRAND)])
    bars = [("/online-degrees/ clicks", -17.2), ("All clicks", -28.6), ("/online-degrees/ non-brand", -31.0), ("/blog/ clicks", -38.1), ("www non-brand clicks", -40.5), ("Non-brand clicks, whole domain", -51.8)]
    bs = "".join(
        f'<text x="250" y="{27+i*40}" text-anchor="end" font-size="14" fill="#fff">{esc(l)}</text>'
        f'<rect class="g" x="262" y="{11+i*40}" width="{abs(v)/60*380:.1f}" height="24" rx="4" fill="{SKY if i == 0 else "#FF8A9A"}"/>'
        f'<text x="{272+abs(v)/60*380:.1f}" y="{28+i*40}" font-size="15" font-weight="700" fill="#fff">▼ {str(v).replace("-", "−")}%</text>' for i, (l, v) in enumerate(bars))
    bar_svg = f'<svg viewBox="0 0 760 250" role="img" aria-label="Change in Search Console clicks, August to November 2026 versus 2025, by measure" class="svg-t bar-grow">{bs}</svg>'
    body = f"""<div class="rv"><div class="scroll-x">{svg}</div><p class="src">Source: Google Search Console (sc-domain:uagc.edu) · As of December 8, 2026 · Grain: monthly clicks, whole domain</p>{table}</div>
<div class="grid2 rv" style="margin-top:48px;align-items:center">
  <div><h3>Every click measure fell. Program pages fell least.</h3><p>Brand demand is steady. What is shrinking is non-brand discovery, mostly Writing Center and blog "how to" pages. Program-page click-through rate actually rose, from 0.33% to 0.95%, but non-brand program clicks are only about 300 a month.</p><p class="src">August to November 2026 vs. the same months of 2025. Compare clicks, not impressions: Google changed how impressions are counted in September 2025.</p></div>
  <div>{bar_svg}</div>
</div>"""
    return k.chapter("baseline", "02", "The new baseline", "The name still pulls. Discovery doesn't.",
                     "A fresh Search Console baseline replaces the 2025 numbers. It splits the story in two: people who already know UAGC keep coming, and people who don't are finding it half as often.", body, tone="dark", split=True)


def ch_scorecard():
    goals = [("Click-through rate 1.5–2%, +15–25K clicks a month", "Retired", "mid", "The baseline can't be reproduced. Non-brand clicks fell 52% instead."),
             ("Master's page position 11.6 → 7", "Worse", "bad", "\"Online master's degree\" terms aren't in the top 100."),
             ("\"Online degrees\" to page 1", "Worse", "bad", "Not in the top 100."),
             ("Organic traffic +20–35%", "Missed", "bad", "−54% sitewide; program pages flat."),
             ("Brand-term ranking", "Fine", "ok", "\"uagc\" ranks #1–2."),
             ("Pages per session 2.9 → 3.8", "Close", "ok", "3.68 (directional; a different tool)."),
             ("Session duration 3.1 → 4.2 min", "Beat", "ok", "5.3 minutes (directional)."),
             ("RFI conversion 6.5–8.5%", "In range", "ok", "7.2% of visits reached the thank-you page (directional; likely fewer, higher-intent visitors)."),
             ("Core Web Vitals: 50%+ mobile URLs good", "Not measured", "mid", "Not re-measured since 2025.")]
    cards = "".join(f'<div class="card"><span class="stamp {c}">{esc(s)}</span><h3>{esc(g)}</h3><p>{esc(d)}</p></div>' for g, s, c, d in goals)
    strike = f"""<div class="rv" style="background:{NAVY};color:#fff;border-radius:16px;padding:48px 40px;margin-top:48px">
  <p class="ch-kicker" style="color:{SKY}">Why the first goal was retired</p>
  <div class="strike">
    <div class="old"><div class="big">0.056%</div><p style="color:rgba(255,255,255,.75)">The click-through rate the 2025 report used as its baseline</p></div>
    <div class="arrow" aria-hidden="true">→</div>
    <div class="new"><div class="big">0.20%</div><p style="color:rgba(255,255,255,.75)">What the report's own Search Console export shows for the same pages and dates</p></div>
  </div>
  <p style="color:rgba(255,255,255,.86);max-width:70ch;margin:24px 0 0">No uagc.edu scope reproduces the 2025 numbers, and the goal didn't add up either. The whole-site figure of 1.04% includes the student portal and isn't comparable. So the old baseline is retired, and nobody should present 0.056% → 1.04% as growth.</p>
</div>"""
    body = f'<div class="rc rv">{cards}</div>{strike}'
    return k.chapter("scorecard", "03", "2025 goals, scored", "On-site behavior improved. Search goals didn't.",
                     "Nine goals from the 2025 roadmap, marked against what the data shows now. The engagement goals landed; every ranking and traffic goal missed.", body, tone="gray", split=True)


def ch_ai():
    schools = [("WGU", 61), ("ASU", 58), ("SNHU", 44), ("Penn State World Campus", 42), ("UMGC", 33), ("Purdue Global", 22), ("UAGC", 0)]
    wafs = "".join(
        f'<div class="waf{" us" if n == "UAGC" else ""}">{k.waffle(round(p * 36 / 100), color=(RED if n == "UAGC" else SKY))}<div class="nm">{esc(n)}</div><div class="pc">{p}%</div></div>'
        for n, p in schools)
    body = f"""<div class="waffles rv">{wafs}</div>
<p class="src rv">Each grid is the 36-answer set: 12 unbranded buyer questions asked of three AI models. A filled square is an answer that names the school; counts are rounded from the reported shares. Source: SEO Intelligence Platform · As of December 7, 2026</p>
<div class="grid3 rv" style="margin-top:40px">
  <div class="card"><h3>0 of 557 citations</h3><p style="margin:0">UAGC isn't cited as a source either. The sites AI answers lean on most are wgu.edu, usnews.com, research.com, Wikipedia, poetsandquants.com and learn.org.</p></div>
  <div class="card"><h3>Best so far: 4.3%</h3><p style="margin:0">UAGC's best week was October 2, 2026. The 2027 target is consistent presence: at least 4 of 36 answers by the end of Q2 and 6 of 36 by year end.</p></div>
  <div class="card"><h3>93% of keywords</h3><p style="margin:0">That is the share of UAGC's ranking keywords that now show an AI Overview, up from 59% in July 2025. Being named in the answer is the new first position.</p></div>
</div>"""
    return k.chapter("ai", "04", "AI answer visibility", "Six competitors get named. UAGC doesn't.",
                     "When a prospective student asks an AI assistant which online university to consider, UAGC isn't in the answer.", body, tone="dark", split=True)


def ch_built():
    nums = [("7", "page templates", "Three paid landing pages, the homepage, the degrees hub, the blog article and a personalized thank-you page."),
            ("49", "reusable modules", "With Drupal and back-end handoff specs. The Drupal build hasn't started and 14 back-end decisions are open."),
            ("57", "programs with copy", "Writer-ready copy for every template and program, each claim tagged verified, update needed or needs a source."),
            ("50/50", "live A/B test", "Content-rich pages vs. current pages since December 1, 2026. Scorecard due in early January 2027.")]
    ncards = "".join(f'<div class="card"><p class="quote" style="font-size:64px;color:{RED}">{n}</p><h3 style="margin-top:8px">{esc(t)}</h3><p style="margin:0;font-size:15px;line-height:22px;color:{GRAY}">{esc(d)}</p></div>' for n, t, d in nums)
    items = [("D1", "Future of Work Skills 2030 study", "none", "34K"), ("D2", "Online vs traditional employer study", "none", "42K"), ("D3", "Online college rankings analysis", "none", "45K"),
             ("D4", "University of Arizona system explainer", "mod", "17K"), ("D5", "Adult learner success analysis", "none", "21K"), ("D6", "6-week intensive courses research", "chg", "9K"),
             ("D7", "True cost of online college", "chg", "15K"), ("D8", "Military education benefits guide", "mod", "26K"), ("R1", "UAGC vs SNHU vs WGU comparison", "drop", "10K"),
             ("R2", "IACBE vs AACSB accreditation", "drop", "6K"), ("R3", "Online vs on-campus MBA study", "none", "20K"), ("R4", "IACBE accredited programs guide", "drop", "3.5K"),
             ("R5", "No GRE required programs", "mod", "19K"), ("R6", "Transfer credit tool", "chg", "13K"), ("R7", "Graduate outcomes 5-year study", "none", "6K"),
             ("R8", "Employer hiring survey", "none", "2.3K"), ("R9", "ROI calculator", "chg", "6K"), ("C1", "How to apply guide", "chg", "5K"),
             ("C2", "Start dates and deadlines hub", "mod", "8K"), ("C3", "Financial aid navigator", "chg", "12K"), ("C4", "Admissions FAQ hub", "chg", "6K"),
             ("C5", "Advisor scheduler", "chg", "3K"), ("C6", "Student success stories", "mod", "4K")]
    tiles = "".join(f'<div class="mt s-{s}"><b>{c}</b><span>{esc(t)}</span><span class="vol">{v}/mo est. in 2025</span></div>' for c, t, s, v in items)
    count = lambda s: sum(1 for i in items if i[2] == s)
    leg = (f'<ul class="legend"><li><i style="background:{BLUE}"></i>Became a page module ({count("mod")})</li><li><i style="background:{SKY}"></i>Changed into something else ({count("chg")})</li>'
           f'<li><i style="background:{LINE}"></i>Dropped or not shipped ({count("drop")})</li><li><i style="background:#fff;border:2px dashed {SILVER}"></i>Not addressed ({count("none")})</li></ul>')
    progs = [("SME articles", 0), ("Research publications", 0), ("Webinar series", 0), ("Media refresh, part 2", 0), ("Student and alumni stories", 0), ("Content hub", 0),
             ("Social and referral partners", 0), ("Content audit and refresh", 1), ("Compliance reviews", 1), ("Newsletter", 1), ("Blog redesign", 2), ("Personalization", 2)]
    lab = {0: ("Not started", "gray"), 1: ("Changed", "sky"), 2: ("Built", "navy")}
    plist = "".join(f'<li style="display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid {LINE};font-size:15px"><span>{esc(n)}</span><span class="chip {lab[s][1]}">{lab[s][0]}</span></li>' for n, s in progs)
    body = f"""<div class="grid4 rv">{ncards}</div>
<h3 class="rv" style="margin:56px 0 8px">The 23 content pieces from the 2025 audit: where each one went</h3>
<div class="rv">{leg}<div class="mtx">{tiles}</div><p class="src">D = discovery, R = research, C = decision. Status from the Project Groundwork map, December 8, 2026. Volumes are the 2025 audit's monthly search estimates.</p></div>
<div class="grid2 rv" style="margin-top:48px;align-items:start">
  <div><h3>The 2026 editorial programs</h3><ul style="list-style:none;margin:8px 0 0;padding:0">{plist}</ul></div>
  <div><p class="quote">The redesign got built. <em>The editorial work never started.</em></p><p style="margin-top:20px">Many planned articles now live as page modules, which helps conversion but doesn't earn new search traffic. Expert bylines, original research, webinars, alumni stories and the content hub are the main gap going into 2027. The content hub is now urgent because of the degree changes.</p></div>
</div>"""
    return k.chapter("built", "05", "What the 2025 plan became", "An SEO content plan turned into a redesign",
                     "The roadmap of about 23 articles, studies and tools became Project Groundwork: a conversion and landing-page redesign built on analytics.", body, split=True)


def ch_portfolio():
    areas = [("Business", 21), ("Education", 12), ("Health Care", 8), ("Social and Behavioral Science", 5), ("Criminal Justice", 4), ("Information Technology", 4), ("Liberal Arts", 3)]
    rows = "".join(f'<div class="unit-row"><span class="nm">{esc(n)}</span><span class="dots" role="img" aria-label="{c} programs">{"<i></i>" * c}</span><span class="ct">{c}</span></div>' for n, c in areas)
    levels = [("Associate", 4, TAN, "#111"), ("Bachelor's", 33, NAVY, "#fff"), ("Master's", 19, BLUE, "#fff"), ("Doctoral", 1, RED, "#fff")]
    lv = ('<div class="levels" role="img" aria-label="57 programs by level: 4 associate, 33 bachelor\'s, 19 master\'s, 1 doctoral">' +
          "".join(f'<span style="flex:{c} 1 0;background:{col};color:{fg}"><b>{c}</b>{n if c > 3 else ""}</span>' for n, c, col, fg in levels) +
          '</div><p class="src" style="margin-top:8px">By level: 4 associate, 33 bachelor\'s, 19 master\'s and 1 doctoral (the DPS in Organizational Leadership).</p>')
    flips = [("BA Business Leadership", "BA Leadership", 0), ("BA Liberal Arts", "BA Applied Liberal Arts", 0), ("BA Psychology", "BA Applied Psychology", 0), ("BA Social Science", "BA Applied Social Science", 0),
             ("Master of Public Health", "MPS Community Health", 0), ("Every PhD and the PsyD", "DPS only, four specializations", 0), ("BA Sociology", "Retired", 1), ("Four associate degrees", "Moved to 60 credits", 0)]
    fl = "".join(f'<div class="flip{" gone" if g else ""}"><span class="was">{esc(a)}</span><span class="now">{esc(b)}</span></div>' for a, b, g in flips)
    body = f"""<div class="grid2 rv" style="align-items:start">
  <div class="panel"><h3 style="margin-bottom:20px">57 programs by subject area</h3><div class="units">{rows}</div><div style="margin-top:28px">{lv}</div><p class="src">Each square is one program. Catalog synced November 25, 2026 and confirmed against live uagc.edu on December 8, 2026.</p></div>
  <div><h3 style="margin-bottom:12px">What was renamed, replaced or retired</h3><div class="flips">{fl}</div>
  <div class="card" style="margin-top:20px;border-left:6px solid {RED}"><h3>Two retired programs still return errors</h3><p style="margin:0">/masters/public-health and /bachelors/sociology both return 403 with internal links still pointing at them. They need 301s to Community Health and Applied Social Science. Fourteen program URLs are broken in total.</p></div>
  <div class="card" style="margin-top:12px;border-left:6px solid {RED}"><h3>The top blog post points at degrees that are gone</h3><p style="margin:0">"PhD vs doctorate" is the biggest blog page and still sends readers to PhD programs. Only the DPS exists now.</p></div></div>
</div>"""
    return k.chapter("portfolio", "06", "Degree portfolio", "57 programs. None has a content plan.",
                     "The catalog changed substantially: renames, a new doctoral model and retirements. The content around those programs hasn't caught up.", body, tone="gray", split=True)


def ch_pillars():
    cols = [("1", "Authority and AI answers", "Expert bylines, original research and consistent brand facts so search and AI engines cite us.", "Discovery"),
            ("2", "Competitive clarity", "Win comparison shoppers: the Arizona brand transition, competitor and accreditation comparisons.", "Research"),
            ("3", "Program discoverability", "Every degree has a current page plus \"What can I do with…\" and \"X vs Y\" content.", "Research · Decision"),
            ("4", "Conversion paths", "Application guide, start dates, financial aid tools and the request-information flow.", "Decision"),
            ("5", "Humanize the brand", "Student and faculty stories. One story, many assets.", "All stages"),
            ("6", "Rich media and reach", "Webinars, video, newsletter, social and partners.", "Discovery"),
            ("7", "Personalization", "Persona paths, a personalized thank-you page and channel-specific landing variants.", "All stages")]
    ch = "".join(f'<div class="col"><span class="no">{n}</span><h3>{esc(t)}</h3><p>{esc(d)}</p><span class="st chip ghost" style="color:{NAVY}">{esc(s)}</span></div>' for n, t, d, s in cols)
    body = f"""<div class="temple rv">
  <div class="roof"><b>More qualified students find, trust and choose us</b></div>
  <div class="cols">{ch}</div>
  <div class="base seo"><b>8 · SEO health</b><span>Quarterly audit and refresh, annual compliance review and the blog redesign hold the pillars up.</span></div>
  <div class="base mig"><b>0 · Migration overrides all</b><span>Move uagc.edu to the Arizona brand without losing search visibility or leads: 1:1 move, one-hop 301s, dual-brand bridge, staged cutover.</span></div>
</div>"""
    return k.chapter("pillars", "07", "Strategic pillars", "Seven pillars on one foundation",
                     "The pillars carry forward from the 2026 proposal, mapped to the funnel. Two things sit underneath all of them, and the migration comes first.", body, split=True)


def ch_degrees():
    lanes = [("p1", "P1", "Fix first", [("MPS Community Health", "Redirect the old MPH URL; \"MPH vs MPS\"; careers piece"), ("BA Applied Psychology", "\"Applied vs psychology\"; careers; path to the MA; salary data"),
                                        ("DPS Organizational Leadership", "Refresh \"PhD vs doctorate\"; \"DPS vs PhD vs EdD\"; a page per specialization"), ("BA Sociology (retired)", "Redirect to Applied Social Science; rewrite the hub posts")]),
             ("p2", "P2", "New and renamed", [("MPS Leadership", "\"MPS vs MBA vs MA Org Management\""), ("BA Leadership", "Explain the rename; \"Leadership vs business administration\""),
                                              ("BA Supply Chain Management", "Careers; \"Supply chain vs operations\""), ("BA Health and Wellness", "Careers; \"vs health care administration\""),
                                              ("BA Business Economics, BA Communication Studies", "One careers piece each"), ("MA Teaching and Learning with Technology", "\"MATLT vs MS Instructional Design\""),
                                              ("BA Applied Liberal Arts, BA Applied Social Science", "What \"applied\" means; the transfer angle")]),
             ("p3", "P3", "High demand, weak ranking", [("Nine established programs", "Business Admin, Health Care Admin, Criminal Justice, Homeland Security, Cyber and more: one careers and one comparison piece each"),
                                                        ("Associate programs", "Refresh \"how long is an associate degree\" for the move to 60 credits")])]
    out = "".join(f'<div class="lane {c}"><div class="p">{p}<small>{esc(s)}</small></div><div class="progs">' + "".join(f'<div class="prog"><b>{esc(n)}</b>{esc(d)}</div>' for n, d in ps) + "</div></div>" for c, p, s, ps in lanes)
    body = f'<div class="lanes rv">{out}</div><p class="src rv">Priority is set by demand, organic traffic at risk and how new the program is. P3 programs sit at an average search position of 45 to 60.</p>'
    return k.chapter("degrees", "08", "Degree content plan", "Three lanes for 57 programs",
                     "Every program gets a current page plus careers and comparison content. The order is set by what is at risk and what is new.", body, tone="gray", split=True)


def ch_roadmap():
    qs = [("Q1", "Fix, measure, decide", NAVY, ["Adopt the Search Console baseline; fix the GA4 tracking break", "P1 degree fixes: redirects, \"PhD vs doctorate\", Applied Psychology", "Correct tuition, aid and transfer facts in copy",
                                                "Read the A/B test scorecard and pick templates", "Confirm the migration destination; start the URL inventory", "Fix every 403 and 404 program URL"]),
          ("Q2", "Build for the new brand", BLUE, ["P2 content for new and renamed programs", "Launch expert bylines with faculty schema", "Full redirect map and dual-brand messaging ready",
                                                   "New-domain Search Console and analytics set up", "Drupal build of the winning templates", "Choose the newsletter platform"]),
          ("Q3", "Migrate", RED, ["Staged cutover with one-hop 301s", "Change of Address for every subdomain", "Move content 1:1; no redesign on cutover day", "Daily monitoring and a rollback plan", "Pause net-new launches during cutover weeks"]),
          ("Q4", "Recover and grow", RIVER, ["Post-migration fixes; expect a 10–30% non-brand dip for 2–4 months", "P3 content hub pieces", "First research publication and webinar pilot", "Plan the program-page consolidation held back from cutover"])]
    cards = "".join(
        f'<div class="card" style="border-top:8px solid {c};padding-top:20px"><p class="quote" style="font-size:72px;color:{c}">{q}</p><h3 style="margin:6px 0 12px">{esc(t)}</h3>'
        f'<ul style="margin:0;padding-left:18px;font-size:14.5px;line-height:21px">' + "".join(f'<li style="margin-bottom:6px">{esc(i)}</li>' for i in items) + "</ul></div>" for q, t, c, items in qs)
    track = f"""<svg viewBox="0 0 1100 96" role="img" aria-label="Migration track across 2027: decide in Q1, inventory and map through Q2, build and test, cutover in Q3, stabilize in Q4" class="svg-t bar-grow">
  <text x="0" y="14" font-size="13" font-weight="700" letter-spacing="1.5" fill="{GRAY}">THE MIGRATION TRACK UNDERNEATH</text>
  <g stroke="{LINE}"><line x1="275" x2="275" y1="22" y2="66"/><line x1="550" x2="550" y1="22" y2="66"/><line x1="825" x2="825" y1="22" y2="66"/></g>
  <rect class="g" x="0" y="28" width="90" height="30" rx="6" fill="{NAVY}"/><text x="10" y="48" font-size="13" font-weight="700" fill="#fff">Decide</text>
  <rect class="g" x="96" y="28" width="320" height="30" rx="6" fill="{NAVY}"/><text x="106" y="48" font-size="13" font-weight="700" fill="#fff">Inventory, benchmark, fix and map</text>
  <rect class="g" x="422" y="28" width="200" height="30" rx="6" fill="{BLUE}"/><text x="432" y="48" font-size="13" font-weight="700" fill="#fff">Build and test</text>
  <rect class="g" x="628" y="28" width="60" height="30" rx="6" fill="{RED}"/><text x="658" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">Launch</text>
  <rect class="g" x="694" y="28" width="406" height="30" rx="6" fill="{RIVER}"/><text x="704" y="48" font-size="13" font-weight="700" fill="#fff">Stabilize, monitor, transition the brand</text>
  <g font-size="13" fill="{GRAY}"><text x="0" y="82">Jan</text><text x="275" y="82">Apr</text><text x="550" y="82">Jul</text><text x="825" y="82">Oct</text><text x="1100" y="82" text-anchor="end">Dec</text></g>
</svg>"""
    body = f"""<div class="grid4 rv" style="align-items:stretch">{cards}</div>
<div class="panel rv" style="margin-top:32px"><div class="scroll-x">{track}</div><p class="src">Q3 is the target window only if the destination decision lands in Q1. If the cutover date moves, Q3 and Q4 move with it. Thirty-day sprints run inside each quarter.</p>
<p style="margin:16px 0 0"><a class="lnk" href="UAGC-Domain-Migration-Visual.html">See the migration plan, visual edition →</a></p></div>
<div class="card rv" style="margin-top:20px;border-left:6px solid {RED}"><h3>The name changes in two steps</h3><p style="margin:0">UAGC keeps its legal name until accreditors and the Department of Education approve the change. Until then, new pages use an endorsement ("[Pathway], provided by UAGC") and say plainly that the degree comes from the University of Arizona Global Campus. Build the Q2 content so the name pattern is one template setting. <a class="lnk" href="UAGC-Domain-Migration-Visual.html#naming">See the naming chapter →</a></p></div>"""
    return k.chapter("roadmap", "09", "2027 roadmap", "Fix. Build. Migrate. Recover.",
                     "The migration takes about six months from decision to cutover, and that sets the shape of the year.", body, split=True)


def ch_targets():
    def bar(frac_a, frac_b):
        return (f'<svg viewBox="0 0 300 14" aria-hidden="true"><rect width="300" height="6" y="4" rx="3" fill="rgba(255,255,255,.14)"/>'
                f'<rect width="{300*frac_b:.0f}" height="6" y="4" rx="3" fill="{SKY}"/><rect x="{300*frac_a-2:.0f}" y="0" width="4" height="14" rx="2" fill="#fff"/></svg>')
    t = [("1 · Brand clicks a month", "Hold the name through cutover", "~57K", "55–60K", bar(.95, .97), "Old and new property combined. The risk is losing brand demand in the move, not growing it."),
         ("2 · www non-brand clicks a year", "Stop the slide", "108K", "85–90K", bar(1, .81), "Falling about 40% a year today. The decline is stopped by Q2."),
         ("3 · Program-page non-brand clicks a year", "Grow where it pays", "~3.8K", "5K", bar(.76, 1), "+30%, driven by P1 and P2 program content."),
         ("4 · Program-page click-through rate", "Hold the gain", "0.72%", "≥ 0.9%", bar(.8, 1), "Already about 0.9–1.0% since mid-2026. Hold it while adding impressions."),
         ("5 · AI answers naming UAGC", "Get into the answer", "0 of 36", "6 of 36", bar(0, .17), "At least 4 of 36 by the end of Q2, 6 of 36 by year end."),
         ("6 · Broken program URLs", "Zero by end of Q1", "14", "0", bar(1, 0.01), "The MPH and Sociology redirects come first."),
         ("7 · Program pages missing Course schema", "Zero by end of Q2", "39", "0", bar(1, 0.01), "Needed for rich results and AI answers."),
         ("8 · Organic request-information sessions", "Re-baseline, then grow", "Index 100", "115", bar(.87, 1), "+15% against a July to November 2026 baseline, reported as an index once the June 2026 tracking change is explained.")]
    cards = "".join(f'<div class="tgt"><span class="k">{esc(kk)}</span><h3>{esc(h)}</h3><div class="fromto"><span class="a">{esc(a)}</span><span class="ar" aria-hidden="true">→</span><span class="b">{esc(b)}</span></div>{svg}<p>{esc(d)}</p></div>'
                    for kk, h, a, b, svg, d in t)
    body = f"""<div class="tgts rv">{cards}</div>
<p class="src rv">White marker = baseline, bar = 2027 target, each on its own scale. Baseline: Google Search Console (sc-domain:uagc.edu), pulled December 8, 2026. Traffic goals use Search Console clicks, not GA4 sessions.</p>
<div class="grid3 rv" style="margin-top:32px">
  <div class="card"><h3>Allow for the dip</h3><p style="margin:0">Targets 2 to 4 are measured old and new property combined, with a 10–30% non-brand dip allowed for 2 to 4 months after cutover.</p></div>
  <div class="card"><h3>Track the new name</h3><p style="margin:0">About 62% of top-query clicks are branded. From cutover, track how much of that intent the new brand captures, not "uagc" traffic.</p></div>
  <div class="card"><h3>Investigate first</h3><p style="margin:0">What shipped around June 24–25, 2026 that halved GA4 organic sessions, and whether the April 20 Writing Center loss is recoverable.</p></div>
</div>"""
    return k.chapter("targets", "10", "2027 targets", "Eight numbers to be judged by",
                     "Every target is scored against the same Search Console scope, every quarter. Most of them are about holding ground through the migration before growing.", body, tone="dark", split=True)


def ch_operating():
    steps = ["Plan", "Create", "Launch", "Measure"]
    cx, cy, r = 210, 210, 150
    parts = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-width="26"/>',
             f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RED}" stroke-width="26" stroke-dasharray="200 742" transform="rotate(-90 {cx} {cy})"><animateTransform attributeName="transform" type="rotate" from="-90 {cx} {cy}" to="270 {cx} {cy}" dur="12s" repeatCount="indefinite"/></circle>']
    for i, s in enumerate(steps):
        a = -math.pi / 2 + i * math.pi / 2
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="40" fill="{NAVY}" stroke="#fff" stroke-width="4"/><text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">{s}</text>')
    parts.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="64" font-weight="800" fill="{NAVY}">30</text><text x="{cx}" y="{cy+30}" text-anchor="middle" font-size="16" fill="{GRAY}">day sprints</text>')
    svg = f'<svg viewBox="0 0 420 420" role="img" aria-label="30-day sprint cycle: plan, create, launch, measure" class="svg-t">{"".join(parts)}</svg>'
    qs = ["Migration destination: a dedicated arizona.edu subdomain (assumed), online.arizona.edu, or a www.arizona.edu subfolder?", "Referral and syndication partners: do we have any?",
          "Blog redesign: what is the status of the agency's tactical plan?", "Newsletter: launched, or still to be decided? The module exists; the platform isn't chosen.",
          "Naming: when is the official name change expected, and what are the pathway names and approved endorsement wording for the interim?"]
    body = f"""<div class="cycle rv"><div>{svg}</div>
<div><h3>How the work runs</h3>
<p><b>Workflow.</b> Topic ideation, an editorial calendar two to three months ahead, draft, review (editor, SEO, compliance, legal when needed), publish, distribute.</p>
<p><b>Stakeholders.</b> Academics, DX, Brand and Content, email marketing and marketing compliance.</p>
<p><b>Recurring.</b> A quarterly SEO refresh list and an annual compliance review.</p>
<p><b>Tooling.</b> Brand facts and AI-answer visibility are tracked in the SEO Intelligence Platform. Add the new brand name and the bridge wording to its brand facts before cutover.</p></div></div>
<h3 class="rv" style="margin:56px 0 16px">Still open</h3><ol class="qs rv">{"".join(f"<li>{esc(q)}</li>" for q in qs)}</ol>"""
    return k.chapter("operating", "11", "Operating model", "Thirty-day sprints. Five open questions.",
                     "The cadence carries over from 2025. What is new is that every sprint has to fit around the migration track.", body, tone="gray", split=True)


def build():
    chapters = [ch_changed(), ch_brand(), ch_scorecard(), ch_ai(), ch_built(), ch_portfolio(), ch_pillars(), ch_degrees(),
                ch_roadmap(), ch_targets(), ch_operating()]
    return k.shell("Unified Digital and Content Strategy 2027: Visual Edition",
                   "A visual walkthrough of the University of Arizona Global Campus digital and content strategy for 2027.",
                   hero(), chapters, "UAGC-Strategy-2027.html", "Read the full strategy", MD,
                   "UAGC-Domain-Migration-Visual.html", "Migration plan")
