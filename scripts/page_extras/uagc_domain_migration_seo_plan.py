import plan_components as pc

KPIS = [
    {"value": "~156K", "label": "Est. monthly organic visits", "note": "Semrush US, November 2026"},
    {"value": "6,162", "label": "Referring domains", "note": "Semrush US, November 2026"},
    {"value": "62%", "label": "Top-query clicks that are branded", "note": "GSC, July 2024–July 2025"},
    {"value": "−10 to −30%", "label": "Expected non-brand dip", "note": "For 2–4 months after cutover", "tone": "down"},
]

TAKEAWAYS = [
    "This is a domain change plus a brand retirement, the riskiest kind of migration.",
    "Recommended destination is a dedicated University of Arizona subdomain with a 1:1 URL move.",
    "Half of organic traffic sits off www (portals, Writing Center, and PDFs), so every host is in scope.",
    "Pages are scored on traffic, links, conversion role, AI and entity value, and whether they're still valid; most move 1:1, retired and duplicate URLs are dropped with a 301.",
    "The name changes in two steps: an endorsed \"provided by UAGC\" interim, then the official change once accreditors and the Department of Education approve.",
    "Plan about 6 months to cutover, keep 301s permanently, and monitor for 12 months after launch.",
]

_SUBDOMAIN_CHART = pc.hbar_chart(
    "Half of organic traffic lives outside www",
    [
        ("www.uagc.edu", 78133),
        ("myuagc.uagc.edu", 46341),
        ("writingcenter.uagc.edu", 15338),
        ("equella.uagc.edu", 9019),
        ("student.uagc.edu", 8030),
        ("apply.uagc.edu", 825),
    ],
    "Source: Semrush US Organic Research · As of November 2026 · Grain: est. monthly visits by host",
    subtitle="Estimated monthly organic visits by uagc.edu host",
    highlight="www.uagc.edu",
)

_OPTIONS = pc.card_grid([
    {"title": "A. Dedicated subdomain", "body": "global.arizona.edu (placeholder). Clean 1:1 paths, easiest rollback, and no overlap with Arizona Online.", "tag": "Chosen", "tone": "red"},
    {"title": "B. Merge into online.arizona.edu", "body": "One online brand, but program overlap forces many-to-one redirects and a deeper, longer dip.", "tag": "Alternative", "tone": "neutral"},
    {"title": "C. Subfolder on www.arizona.edu", "body": "Strongest authority inheritance, but tied to the main site's CMS, governance, and release calendar.", "tag": "Alternative", "tone": "neutral"},
])

_TIMELINE = pc.stepper([
    {"label": "Decide", "when": "T-26 to T-24", "body": "Lock the destination, final name, hostnames, owners, and launch window."},
    {"label": "Inventory and benchmark", "when": "T-24 to T-16", "body": "Crawl every host, build the URL inventory, and freeze benchmarks."},
    {"label": "Fix and map", "when": "T-16 to T-8", "body": "Fix chains and 404s, flatten Ashford redirects, and build redirect maps per host."},
    {"label": "Build and test", "when": "T-8 to T-2", "body": "Stand up staging and test redirects until 100% of P1 and P2 URLs pass."},
    {"label": "Pre-launch", "when": "T-2 to T-0", "body": "Freeze content, verify Search Console and Bing, and ready press and outreach."},
    {"label": "Launch", "when": "T-0", "body": "Run the launch sequence with a 72-hour war room."},
    {"label": "Stabilize", "when": "T+1 to T+12 weeks", "body": "Monitor daily then weekly, fix 404s, and update entity listings."},
    {"label": "Consolidate (if option B)", "when": "T+8 to T+20 weeks", "body": "Merge overlapping program and blog content in a second redirect wave."},
    {"label": "Endorsed interim", "when": "Until approval", "body": "\"[Pathway], provided by UAGC\"; the legal name stays in schema, disclosures and listings."},
    {"label": "Official name change", "when": "On approval", "body": "Accreditors and the Department of Education approve; switch titles and schema and run the entity updates."},
    {"label": "Transition brand", "when": "6 to 12 months later", "body": "Drop \"formerly UAGC\" as old-name demand fades; keep redirects permanently."},
], start=0)

_KEEP_DROP = pc.card_grid([
    {"title": "Protect", "body": "7+ points or a live conversion page. Move 1:1, unchanged on cutover day; hand-tested.", "tag": "Keep", "tone": "navy"},
    {"title": "Keep", "body": "4 to 6 points. Move 1:1 by rule, spot-tested.", "tag": "Keep", "tone": "blue"},
    {"title": "Keep, fix later", "body": "2 to 3 points or dated content. Move 1:1, then refresh or merge from T+8 weeks.", "tag": "Keep", "tone": "river"},
    {"title": "Drop: 301", "body": "Retired, duplicate or ended, but has traffic, links or indexing. 301 to the nearest equivalent.", "tag": "Drop", "tone": "orange"},
    {"title": "Drop: 410", "body": "No clicks, no links, no equivalent and signed off, or Legal requires removal.", "tag": "Drop", "tone": "red"},
])

INSERT_AFTER = {
    "61-how-importance-is-scored!": _KEEP_DROP,
    "12-where-the-traffic-lives-by-subdomain!": _SUBDOMAIN_CHART,
    "3-destination-dedicated-subdomain-chosen-with-two-alternatives": _OPTIONS,
    "13-timeline!": _TIMELINE,
}
