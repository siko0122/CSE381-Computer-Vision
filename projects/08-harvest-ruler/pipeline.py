import cv2 as cv
import numpy as np
from common import read, write, camera, config, label, grey


def process(folder, out):
    """Map segmented produce contours onto the measured plane of an ArUco reference."""
    im = read(folder / "photo.jpg")
    K, d = camera(folder, im)
    im = cv.undistort(im, K, d)
    cfg = config(folder)
    detector = cv.aruco.ArucoDetector(
        cv.aruco.getPredefinedDictionary(cv.aruco.DICT_4X4_50)
    )
    qs, ids, _ = detector.detectMarkers(grey(im))
    if ids is None or cfg["marker_id"] not in ids:
        raise ValueError("Reference marker missing or unreadable.")
    q = qs[list(ids.ravel()).index(cfg["marker_id"])][0]
    side = cfg["marker_mm"]
    H = cv.getPerspectiveTransform(
        q, np.float32([[0, 0], [side, 0], [side, side], [0, side]])
    )
    sat = cv.cvtColor(im, cv.COLOR_BGR2HSV)[:, :, 1]
    _, mask = cv.threshold(
        cv.GaussianBlur(sat, (5, 5), 0), 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU
    )
    mask = cv.morphologyEx(mask, cv.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cs, _ = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    objects = []
    for c in sorted(cs, key=lambda c: cv.boundingRect(c)[0]):
        if cv.contourArea(c) < im.shape[0] * im.shape[1] * 0.002:
            continue
        metric = cv.perspectiveTransform(c.astype(np.float32), H)
        _, size, _ = cv.minAreaRect(metric)
        short, long = sorted(size)
        x, y, w, h = cv.boundingRect(c)
        label(im, f"{long:.1f} x {short:.1f} mm", (x, max(20, y - 6)), 0.48)
        cv.drawContours(im, [c], -1, (85, 240, 190), 2)
        objects.append(dict(major_mm=round(long, 1), minor_mm=round(short, 1)))
    write(out / "preview.jpg", im)
    write(out / "mask.png", mask)
    return dict(count=len(objects), objects=objects, reference_mm=side)
