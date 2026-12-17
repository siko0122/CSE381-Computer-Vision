"""Small I/O and geometry functions used by this standalone repository."""

import json

import cv2 as cv

import numpy as np


def read(path, flag=cv.IMREAD_COLOR):
    img = cv.imread(str(path), flag)
    if img is None:
        raise ValueError(f"Cannot read {path}")
    return img


def write(path, img):
    if not cv.imwrite(str(path), img):
        raise OSError(f"Cannot write {path}")


def config(folder):
    return json.loads((folder / "config.json").read_text(encoding="utf-8"))


def order(points):
    points = np.asarray(points, dtype=np.float32).reshape(4, 2)
    centre = points.mean(axis=0)
    angles = np.arctan2(points[:, 1] - centre[1], points[:, 0] - centre[0])
    ring = points[np.argsort(angles)]
    return np.roll(ring, -np.argmin(ring.sum(axis=1)), axis=0)


def corners(w, h):
    return np.float32([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]])


def label(img, text, xy, scale=0.55):
    cv.putText(
        img, str(text), xy, cv.FONT_HERSHEY_SIMPLEX, scale, (22, 30, 32), 4, cv.LINE_AA
    )
    cv.putText(
        img,
        str(text),
        xy,
        cv.FONT_HERSHEY_SIMPLEX,
        scale,
        (165, 248, 220),
        1,
        cv.LINE_AA,
    )
