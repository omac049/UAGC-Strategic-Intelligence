import plan_components as pc

KPIS = [
    {"value": "−54%", "label": "Est. organic traffic", "note": "Semrush, Jul 2025 to Nov 2026", "tone": "down"},
    {"value": "−72%", "label": "Ranking keywords", "note": "Semrush, Jul 2025 to Nov 2026", "tone": "down"},
    {"value": "+8%", "label": "/online-degrees/ traffic", "note": "Semrush, Jul 2025 to Nov 2026", "tone": "up"},
    {"value": "0.056%", "label": "CTR baseline retired", "note": "Didn't match its own Search Console export"},
]

TAKEAWAYS = [
    "Organic search shrank: Semrush traffic fell 54% and ranking keywords fell 72% since July 2025.",
    "Peers held up better (SNHU +0.2%, Purdue Global −24%), so the market explains only part of the drop.",
    "Program pages held steady on traffic, but none of the audit's generic head terms rank in the top 100.",
    "The audit's CTR and click goals can't be scored until a same-scope Search Console baseline is set.",
]

SRC = "Source: Semrush, US database, monthly snapshots · As of December 8, 2026 · Grain: month (July 2025 vs. November 2026)"

INSERT_AFTER = {
    "headline": pc.hbar_chart(
        "Most Semrush search metrics fell by half or more",
        [
            ("Organic traffic (est.)", -54),
            ("Ranking keywords", -72),
            ("Positions 1–3", -53),
            ("Positions 4–10", -59),
            ("/online-degrees/ traffic", 8),
        ],
        SRC,
        subtitle="Change from July 2025 (audit) to November 2026, uagc.edu",
        unit="%",
        polarity=True,
    ),
    "the-baseline-itself-is-inconsistent": pc.callout(
        "warning",
        "The 2025 CTR baseline is retired",
        "<p>The audit's 0.056% CTR, 25.8K clicks, and 45.7M impressions don't match the Search Console "
        "export saved next to it (0.20% CTR for /online-degrees/). Don't score goals against it. Set one "
        "documented baseline (property, filter, and date range) and restate the goals from that.</p>",
    ),
    "2-semrush-trend-us-monthly!": pc.hbar_chart(
        "UAGC lost more organic traffic than its peers",
        [("snhu.edu", 0.2), ("purdueglobal.edu", -24), ("uagc.edu", -54)],
        SRC.replace("Grain: month", "Grain: month, per domain"),
        subtitle="Change in estimated US organic traffic, July 2025 to November 2026",
        unit="%",
        polarity=True,
    ),
}
