#!/usr/bin/env python3
"""Build the visual-edition pages (hand-designed, chapter-based) for the two current plans.

    python3 scripts/build_visual_pages.py            # both
    python3 scripts/build_visual_pages.py migration  # one

The markdown files stay the source of truth. When a number changes there, change it in
scripts/visual_migration.py or scripts/visual_strategy.py and rebuild. Styles: assets/uagc-visual.css.
"""
import importlib
import os
import sys

SCRIPTS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPTS)
sys.path.insert(0, SCRIPTS)

PAGES = ["visual_migration", "visual_strategy"]

if __name__ == "__main__":
    wanted = sys.argv[1:]
    for name in PAGES:
        if wanted and not any(w.lower() in name for w in wanted):
            continue
        mod = importlib.import_module(name)
        with open(os.path.join(ROOT, mod.OUT), "w", encoding="utf-8") as f:
            f.write(mod.build())
        print("wrote", mod.OUT)
