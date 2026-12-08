import plan_components as pc

KPIS = [
    {"value": "7", "label": "Page templates", "note": "Paid, organic, and post-RFI"},
    {"value": "49", "label": "Reusable modules", "note": "GLOBAL-COMPONENTS.md"},
    {"value": "57", "label": "Programs in the catalog", "note": "Synced November 25, 2026"},
    {"value": "Live", "label": "Omar A/B test", "note": "Since December 1, 2026"},
]

TAKEAWAYS = [
    "Project Groundwork is a conversion and landing-page redesign, not the SEO content machine the 2025 roadmap planned.",
    "Most old content ideas came back as page modules, such as transfer credit, start dates, cost, and FAQs, rather than standalone articles.",
    "Seven of the 12 items in the 2026 content roadmap have nothing in Groundwork yet, including SME articles, research, and the content hub.",
    "The degree catalog changed, so renamed programs, old URLs, and blog posts for retired degrees need fixing before copy ships.",
]

_TEMPLATES = [
    {"title": "request-info-v5", "tag": "Paid", "tone": "red", "body": "About 16 modules with the RFI form in the hero."},
    {"title": "degree-programs-v7", "tag": "Paid", "tone": "red", "body": "About 16 modules built around the full Program Explorer."},
    {"title": "online-college-courses-v5", "tag": "Paid", "tone": "red", "body": "Lean, about 10 modules; leads with a free trial course."},
    {"title": "Organic homepage", "tag": "Organic", "tone": "blue", "body": "About 14 modules; no form in the hero, persona paths, and a cost estimator."},
    {"title": "Online degrees hub", "tag": "Organic", "tone": "blue", "body": "About 16 modules: explorer, tuition band, testimonials, and journey steps."},
    {"title": "Blog article", "tag": "Organic", "tone": "blue", "body": "TOC, contextual CTA, and a sticky sidebar with a program filter."},
    {"title": "Thank-you page", "tag": "Post-RFI", "tone": "river", "body": "Personalized hero, next steps, advisors, and a time-to-graduation calculator."},
]

_SRC = "Source: Project Groundwork repo vs. UAGC content roadmaps · As of December 8, 2026 · Grain: roadmap item"

INSERT_AFTER = {
    "2-site-structure-7-templates-8-prototype-routes!": pc.card_grid(_TEMPLATES),
    "2025-roadmap-and-priority-list!": pc.segmented_bar(
        "2025 roadmap: most items survive as modules",
        [("Built as a module", 6), ("Changed", 8), ("Not addressed or dropped", 3)],
        _SRC,
        subtitle="Status in Groundwork of the 17 items in the 2025 roadmap and priority list",
    ),
    "2026-content-roadmap-pdf!": pc.segmented_bar(
        "2026 roadmap: most editorial programs are not addressed",
        [("Built", 2), ("Changed", 3), ("Not addressed", 7)],
        _SRC,
        subtitle="Status in Groundwork of the 12 items in the 2026 content roadmap PDF",
    ),
}
