"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys
import numpy as np

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
truth = json.loads((here / "sample/truth.json").read_text())
err = float(
    np.linalg.norm(
        np.array(r["outer_corners_px"]) - truth["outer_corners_px"], axis=1
    ).mean()
)
assert (
    err < 8
    and max(abs(np.array(r["player_fraction_xy"]) - truth["player_fraction_xy"])) < 0.02
)
print(
    f"Mean boundary corner error {err:.1f} px; player projection within 2% on both axes."
)
