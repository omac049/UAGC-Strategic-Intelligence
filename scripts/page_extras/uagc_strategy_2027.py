"""Visuals for UAGC-Strategy-2027.html. Search Console and AI visibility figures only (public repo)."""
import plan_components as pc

GSC_SOURCE = "Source: Google Search Console (sc-domain:uagc.edu) · As of December 8, 2026 · Grain: monthly"

KPIS = [
    {"value": "57", "label": "Live degree programs", "note": "December 2026"},
    {"value": "−52%", "label": "Non-brand search clicks", "note": "Aug–Nov 2026 vs. 2025", "tone": "down"},
    {"value": "0 of 36", "label": "AI answers naming UAGC", "note": "December 7, 2026"},
    {"value": "Q3 2027", "label": "Target migration window", "note": "If the decision lands in Q1"},
]

TAKEAWAYS = [
    "Brand search is steady; non-brand discovery fell by about half in a year.",
    "Program pages held up best, but they earn only about 300 non-brand clicks a month.",
    "AI answers name competitors in 22–61% of buyer questions and UAGC in none.",
    "The move to the Arizona brand sets the shape of 2027: fix in Q1, build in Q2, migrate in Q3, and recover in Q4.",
]

MONTHS = ["Aug 2025", "Sep 2025", "Oct 2025", "Nov 2025", "Dec 2025", "Jan 2026", "Feb 2026", "Mar 2026",
          "Apr 2026", "May 2026", "Jun 2026", "Jul 2026", "Aug 2026", "Sep 2026", "Oct 2026", "Nov 2026"]
BRAND = [69224, 67331, 65762, 54543, 53857, 65698, 58208, 62265,
         58192, 64253, 56407, 59959, 61184, 57545, 56683, 53659]
NON_BRAND = [30611, 50805, 31013, 34665, 27998, 24999, 25860, 31464,
             33746, 24761, 16989, 15984, 12387, 20358, 19415, 18673]

trend = pc.line_chart(
    "Brand clicks hold; non-brand clicks fall by about half",
    MONTHS,
    [("Brand", BRAND), ("Non-brand", NON_BRAND)],
    GSC_SOURCE,
    subtitle="Monthly Search Console clicks, whole domain, August 2025 to November 2026",
)

change = pc.hbar_chart(
    "Every click measure fell; program pages fell least",
    [
        ("/online-degrees/ clicks", -17.2),
        ("All clicks", -28.6),
        ("/online-degrees/ non-brand", -31.0),
        ("/blog/ clicks", -38.1),
        ("www non-brand clicks", -40.5),
        ("Non-brand clicks", -51.8),
    ],
    "Source: Google Search Console (sc-domain:uagc.edu) · As of December 8, 2026 · Grain: four-month totals",
    subtitle="Change in Search Console clicks, Aug–Nov 2026 vs. Aug–Nov 2025 (impressions are not comparable)",
    unit="%",
    polarity=True,
    value_fmt=lambda v: f"{v:.1f}%".replace("-", "−"),
)

ai_share = pc.hbar_chart(
    "AI answers name six competitors, never UAGC",
    [("WGU", 61), ("ASU", 58), ("SNHU", 44), ("Penn State World Campus", 42),
     ("UMGC", 33), ("Purdue Global", 22), ("UAGC", 0)],
    "Source: SEO Intelligence Platform · As of December 7, 2026 · Grain: weekly 36-answer set",
    subtitle="Share of 36 AI answers (12 unbranded buyer questions, three models) that name each school",
    unit="%",
    highlight="UAGC",
)

roadmap = pc.stepper([
    {"label": "Fix, measure, decide", "when": "Q1 2027",
     "body": "Adopt the Search Console baseline, fix P1 programs and broken URLs, and confirm the migration destination."},
    {"label": "Build for the new brand", "when": "Q2 2027",
     "body": "Ship P2 program content, launch SME bylines, and ready the redirect map and new-domain tracking."},
    {"label": "Migrate", "when": "Q3 2027",
     "body": "Run a staged 1:1 cutover with one-hop 301s, Change of Address, and daily monitoring."},
    {"label": "Recover and grow", "when": "Q4 2027",
     "body": "Fix post-migration issues, publish P3 hub content, and pilot research and webinars."},
], title="2027 at a glance")

INSERT_AFTER = {
    "211-search-console-baseline-pulled-december-8-2026": [trend, change, ai_share],
    "5-2027-roadmap": roadmap,
}
