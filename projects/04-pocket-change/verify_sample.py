"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
truth = json.loads((here / "sample/truth.json").read_text())
assert (
    sorted(x["piastres"] for x in r["detections"]) == sorted(truth["piastres"])
    and r["total_egp"] == truth["total_egp"]
)
print(
    f"{r['count']} coins classified; total {r['total_egp']:.2f} EGP matched the reference."
)
