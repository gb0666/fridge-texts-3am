"""Fridge texting its owner at 3 a.m. - make.fun entry."""

import os
from pathlib import Path

# The fridge has watched this exact scene repeat all night long.
fridge_message = "You opened me six times tonight. The answer is still cheese."

assert "\n" not in fridge_message, "entry must stay on one line"
assert len(fridge_message) <= 140, "entry is over the character limit"

destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
destination.mkdir(parents=True, exist_ok=True)
(destination / "entry.txt").write_text(fridge_message, encoding="utf-8")
