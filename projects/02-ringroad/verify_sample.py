"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
truth = json.loads((here / "sample/truth.json").read_text())
assert (
    r["paired_raw_detections"] == truth["frames_with_two_visible_lanes"] == r["frames"]
)
print(
    f"Both lanes detected in {r['paired_raw_detections']}/{r['frames']} frames. Coverage does not measure lateral error."
)
