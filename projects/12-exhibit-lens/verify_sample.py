"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
truth = json.loads((here / "sample/truth.json").read_text())
assert (
    r["frames"] == r["anchored_frames"] == truth["frames"]
    and all(
        r["observations_by_marker"][str(i)] == r["frames"]
        for i in truth["expected_ids"]
    )
    and r["median_corner_reprojection_px"] < 1
)
print(
    f"Both exhibits anchored in all {r['frames']} frames; median corner residual {r['median_corner_reprojection_px']} px."
)
