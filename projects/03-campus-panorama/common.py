"""Small I/O and geometry functions used by this standalone repository."""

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


def grey(img):
    return cv.cvtColor(img, cv.COLOR_BGR2GRAY)


def corners(w, h):
    return np.float32([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]])
