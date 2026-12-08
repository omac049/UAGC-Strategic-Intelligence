import plan_components as pc

KPIS = [
    {"value": "0.056%", "label": "2025 CTR baseline (retired)", "note": "Could not be reproduced"},
    {"value": "15–\u206025K", "label": "Monthly click goal (retired)", "note": "12-month target"},
    {"value": "90 days", "label": "Sprint plan length (retired)", "note": "Three 30-day sprints"},
    {"value": "Superseded", "label": "By the 2027 strategy", "note": "December 8, 2026"},
]

TAKEAWAYS = [
    "This 2025 roadmap is kept for history only, and its targets no longer guide the work.",
    "Its 0.056% CTR baseline could not be reproduced, so its click goals and sprint impact estimates are retired.",
    'The current plan is the <a href="UAGC-Strategy-2027.html">UAGC Strategy 2027</a>; start there.',
]

INSERT_AFTER = {
    "sprint-based-production-timeline!": pc.stepper([
        {"label": "Crisis recovery", "when": "Days 1–30",
         "body": "Quick-win pages: accreditation guide, brand explainer, no-GRE programs, and competitor comparison."},
        {"label": "Quick wins expansion", "when": "Days 31–60",
         "body": "Research studies, an adult learner blog series, and a transfer credit calculator."},
        {"label": "Strategic foundation", "when": "Days 61–90",
         "body": "Decision-stage content: application guide, financial aid tool, start dates hub, and success stories."},
    ], title="The 2025 plan in three sprints (retired)"),
}
