import cv2 as cv
import numpy as np
from common import read, write, grey, config, label


def process(folder, out):
    """Count circular coins using a known square and a denomination-specific size table."""
    img = read(folder / "photo.jpg")
    cfg = config(folder)
    q = np.float32(cfg["reference_corners"])
    px_mm = (
        np.linalg.norm(q - np.roll(q, 1, axis=0), axis=1).mean()
        / cfg["reference_side_mm"]
    )
    sizes = np.float64(cfg["diameters_mm"])
    values = cfg["values_piastres"]
    blur = cv.GaussianBlur(grey(img), (7, 7), 1.6)
    circles = cv.HoughCircles(
        blur,
        cv.HOUGH_GRADIENT,
        1,
        round(sizes.min() * px_mm * 0.8),
        param1=80,
        param2=30,
        minRadius=max(3, int((sizes.min() - 2) * px_mm / 2)),
        maxRadius=int((sizes.max() + 2) * px_mm / 2),
    )
    detections, total = [], 0
    for x, y, r in [] if circles is None else circles[0]:
        if cv.pointPolygonTest(q, (float(x), float(y)), False) >= 0:
            continue
        diameter = 2 * r / px_mm
        i = int(np.argmin(abs(sizes - diameter)))
        value = (
            int(values[i]) if abs(sizes[i] - diameter) <= cfg["tolerance_mm"] else None
        )
        total += value or 0
        detections.append(
            dict(
                centre_px=[round(float(x), 1), round(float(y), 1)],
                diameter_mm=round(float(diameter), 2),
                piastres=value,
            )
        )
        cv.circle(img, (round(x), round(y)), round(r), (75, 235, 166), 2)
        label(
            img,
            "review" if value is None else f"{value} pt",
            (round(x) - 22, round(y) + 5),
        )
    write(out / "preview.jpg", img)
    return dict(
        count=len(detections),
        total_egp=total / 100,
        detections=detections,
        pixels_per_mm=round(float(px_mm), 2),
    )
