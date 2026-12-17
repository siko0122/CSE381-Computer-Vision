"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys
import numpy as np

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
a = np.load(output / "radiance.npy")
assert (
    np.isfinite(a).all()
    and a.max() > 1
    and r["recovered_channels"] == r["middle_clipped_channels"] > 0
)
print(
    f"{r['recovered_channels']:,} clipped middle-exposure channel samples had a usable alternate exposure."
)
