"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys
import numpy as np

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
truth = json.loads((here / "sample/truth.json").read_text())
wanted = truth["canvas_px"]
assert (
    r["views"] == 3
    and max(abs(np.array(r["canvas_px"]) - wanted)) <= 5
    and all(p["inliers"] >= 40 for p in r["pairs"])
)
print(
    "Three views stitched; pairwise RANSAC inliers: "
    + ", ".join(str(p["inliers"]) for p in r["pairs"])
    + "."
)
