# Page extras

One optional Python file per plan page adds visuals on top of the markdown. The file name is the
markdown name in lowercase with `-` turned into `_` (for example `uagc_strategy_2027.py`).

```python
import plan_components as pc

KPIS = [  # up to 4 tiles under the page header
    {"value": "57", "label": "Live degree programs", "note": "December 2026"},
    {"value": "−52%", "label": "Non-brand search clicks", "note": "Aug–Nov 2026 vs 2025", "tone": "down"},
]
TAKEAWAYS = ["Short sentence one.", "Short sentence two."]  # 3-5 points, shown first
INSERT_AFTER = {  # heading id -> HTML; inserted after the first paragraph or list under it
    "21-scorecard-2025-plan-vs-what-happened": pc.hbar_chart(...),
    "12-timeline!": pc.stepper([...]),  # "!" = right under the heading
}
```

Build one page: `python3 scripts/build_plan_pages.py strategy`. Components are documented in
`docs/design-system.md`.
