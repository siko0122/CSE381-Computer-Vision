"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys
import csv
import numpy as np

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
truth = json.loads((here / "sample/truth.json").read_text())
rows = list(csv.reader((output / "occupancy.csv").open()))[1:]
pred = np.array([list(map(int, row[3:])) for row in rows])
gt = np.array(truth["bay_states"])
acc = np.mean(gt == pred)
assert gt.shape == pred.shape and acc > 0.95
print(
    f"{int((gt == pred).sum())}/{gt.size} bay-frame states matched ({100 * acc:.1f}%)."
)
