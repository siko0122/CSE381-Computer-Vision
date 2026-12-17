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


def grey(img):
    return cv.cvtColor(img, cv.COLOR_BGR2GRAY)


def camera(folder, img):
    cfg = json.loads((folder / "camera.json").read_text())
    if tuple(cfg["size"]) != (img.shape[1], img.shape[0]):
        raise ValueError("Camera calibration resolution must match the input.")
    return np.float64(cfg["K"]), np.float64(cfg["dist"])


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
