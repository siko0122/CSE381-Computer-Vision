"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
assert r["tile_median_sd_after"] < r["tile_median_sd_before"] * 0.5
print(
    f"Spread of tile medians fell from {r['tile_median_sd_before']} to {r['tile_median_sd_after']} grey levels on one tag."
)
