"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys
import numpy as np

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
truth = json.loads((here / "sample/truth.json").read_text())
q = np.array(r["corners_px"])
err = float(np.linalg.norm(q - np.array(truth["corners_px"]), axis=1).mean())
assert err < 5 and 1 < r["ink_coverage_pct"] < 35
print(f"Mean corner error {err:.2f} px on one page.")
