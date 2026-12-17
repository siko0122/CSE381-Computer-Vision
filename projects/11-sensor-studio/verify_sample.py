"""Check outputs from the bundled sample only. Run main.py first."""

from pathlib import Path
import json
import sys
import numpy as np
import cv2 as cv

here = Path(__file__).resolve().parent
output = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "output"
r = json.loads((output / "results.json").read_text())
p = [
    cv.imread(str(output / f"stage-{i}.png"), cv.IMREAD_UNCHANGED) for i in range(1, 5)
]
assert (
    p[0].ndim == 2
    and all(im.shape[:2] == p[0].shape for im in p)
    and p[-1].mean() > p[2].mean()
)
from pipeline import stages

m = np.zeros((20, 20), np.uint16)
m[0::2, 0::2] = 4095
layers, _ = stages(m, 0, 4095, 1)
assert layers[1][10, 10].tolist() == [0, 0, 255]
print("Four stages rendered; a red-only RGGB test reconstructed the red channel.")
