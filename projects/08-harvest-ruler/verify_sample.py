"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys
import numpy as np

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
truth = json.loads((here / "sample/truth.json").read_text())
axes = np.array([[v["major_mm"], v["minor_mm"]] for v in r["objects"]])
err = float(np.abs(axes - truth["axes_mm"]).mean())
assert len(axes) == 3 and err < 1
print(f"Mean absolute axis error {err:.2f} mm across six simulated dimensions.")
