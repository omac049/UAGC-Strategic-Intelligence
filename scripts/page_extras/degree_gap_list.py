import plan_components as pc

KPIS = [
    {"value": "57", "label": "Live degree programs", "note": "uagc.edu, December 8, 2026"},
    {"value": "10", "label": "Launched or renamed", "note": "Since summer 2025"},
    {"value": "1", "label": "Doctoral program", "note": "DPS only; PhDs and PsyD gone"},
    {"value": "2", "label": "Program URLs returning 403", "note": "MPH and Sociology", "tone": "down"},
]

TAKEAWAYS = [
    "None of the 57 live programs has a program-level content plan in the strategy docs.",
    "Two retired program URLs (MPH and Sociology) return 403 and need 301 redirects now.",
    "Doctoral is now DPS only, so PhD-focused content points to programs UAGC no longer offers.",
    "Start with four P1 programs, then give the new and renamed programs their first content.",
]

CATALOG = pc.segmented_bar(
    "Live catalog by degree level",
    [("Associate", 4), ("Bachelor's", 33), ("Master's", 19), ("Doctoral", 1)],
    "Source: uagc.edu program listing pages · As of December 8, 2026 · Grain: live degree program",
    subtitle="57 degree programs; bachelor's make up more than half (Post-Bacc Teaching Certificate not counted)",
)

URL_FIXES = pc.callout(
    "warning", "Two 301 redirects fix the broken URLs",
    "<p><code>/masters/public-health</code> (403) should 301 to <code>/masters/community-health</code>, and "
    "<code>/bachelors/sociology</code> (403 after its redirect) should 301 to <code>/bachelors/social-science</code>. "
    "Together these URLs drew 704 Search Console clicks in 2024–25. The renamed programs kept their slugs, so they need "
    "only title and meta updates.</p>",
)

PRIORITY = (
    '<p class="figure-title">Priority programs at a glance</p>'
    + pc.card_grid([
        {"tag": "P1", "tone": "red", "title": "MPS Community Health",
         "body": "301 the MPH URL, then write “MPH vs MPS in Community Health”."},
        {"tag": "P1", "tone": "red", "title": "BA Applied Psychology",
         "body": "Write “Applied psychology vs psychology degree” and add career and salary rows."},
        {"tag": "P1", "tone": "red", "title": "DPS Organizational Leadership",
         "body": "Point the PhD vs doctorate post to the DPS; add one page per specialization."},
        {"tag": "P1", "tone": "red", "title": "BA Sociology (retired)",
         "body": "301 to Applied Social Science and redirect sociology career posts."},
        {"tag": "P2", "tone": "blue", "title": "MPS Leadership",
         "body": "Write “MPS vs MBA vs MA Org Management” with the AI-ready leadership angle."},
        {"tag": "P2", "tone": "blue", "title": "BA Leadership",
         "body": "Write “Leadership vs business administration degree” and explain the rename."},
        {"tag": "P2", "tone": "blue", "title": "BA Supply Chain Management",
         "body": "Write “What can you do with a supply chain degree” and a vs operations piece."},
        {"tag": "P2", "tone": "blue", "title": "BA Health and Wellness",
         "body": "Write a careers piece and “Health and wellness vs health care administration”."},
    ])
)

INSERT_AFTER = {
    "1-headline": CATALOG,
    "3-live-url-problems-checked-dec-8!": URL_FIXES,
    "4-suggested-content-per-gap": PRIORITY,
}
