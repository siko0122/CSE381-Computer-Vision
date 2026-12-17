"""Fit a pinhole camera from real chessboard captures; dimensions count inner corners."""

import argparse
import json
from pathlib import Path
import cv2 as cv
import numpy as np


def fit(paths, cols, rows, square):
    grid = np.zeros((cols * rows, 3), np.float32)
    grid[:, :2] = np.mgrid[:cols, :rows].T.reshape(-1, 2) * square
    views = []
    size = None
    for p in paths:
        img = cv.imread(str(p), cv.IMREAD_GRAYSCALE)
        if img is None:
            continue
        if size and size != img.shape[::-1]:
            raise ValueError("All captures must use the same resolution.")
        size = img.shape[::-1]
        found, pts = cv.findChessboardCornersSB(img, (cols, rows))
        if found:
            views.append(pts)
    if len(views) < 6:
        raise ValueError("Need at least six usable board views with different tilts.")
    rms, K, d, _, _ = cv.calibrateCamera([grid] * len(views), views, size, None, None)
    return dict(
        size=size,
        K=K.tolist(),
        dist=d.ravel().tolist(),
        rms_px=rms,
        accepted_views=len(views),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--cols", type=int, default=9)
    p.add_argument("--rows", type=int, default=6)
    p.add_argument("--square-mm", type=float, default=20)
    a = p.parse_args()
    a.out.write_text(
        json.dumps(
            fit(sorted(a.folder.iterdir()), a.cols, a.rows, a.square_mm), indent=2
        )
    )
