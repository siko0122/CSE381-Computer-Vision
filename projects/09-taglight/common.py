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


def order(points):
    points = np.asarray(points, dtype=np.float32).reshape(4, 2)
    centre = points.mean(axis=0)
    angles = np.arctan2(points[:, 1] - centre[1], points[:, 0] - centre[0])
    ring = points[np.argsort(angles)]
    return np.roll(ring, -np.argmin(ring.sum(axis=1)), axis=0)


def corners(w, h):
    return np.float32([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]])


def find_page(img):
    g = cv.GaussianBlur(grey(img), (5, 5), 0)
    edges = cv.morphologyEx(
        cv.Canny(g, 30, 100), cv.MORPH_CLOSE, np.ones((5, 5), np.uint8)
    )
    _, light = cv.threshold(g, 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU)
    area = g.size
    options = []
    for mask in (edges, light):
        contours, _ = cv.findContours(mask, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)
        for c in contours:
            poly = cv.approxPolyDP(c, 0.022 * cv.arcLength(c, True), True)
            if (
                len(poly) == 4
                and cv.isContourConvex(poly)
                and 0.12 * area < cv.contourArea(poly) < 0.97 * area
            ):
                options.append(poly)
    if not options:
        raise ValueError("No page boundary found. Include the full contrasting border.")
    return order(max(options, key=cv.contourArea))


def rectify(img, q, size=None):
    a, b, c, d = q
    if size is None:
        size = (
            max(2, round(max(np.linalg.norm(b - a), np.linalg.norm(c - d)))),
            max(2, round(max(np.linalg.norm(d - a), np.linalg.norm(c - b)))),
        )
    H = cv.getPerspectiveTransform(q, corners(*size))
    return cv.warpPerspective(img, H, size)
