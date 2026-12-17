"""Small I/O and geometry functions used by this standalone repository."""

import json

import cv2 as cv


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
