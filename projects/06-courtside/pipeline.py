import cv2 as cv
import numpy as np
from common import read, write, config, corners, order, label


def process(folder, out):
    """Fit the outer white court lines and project the view into a rectangular template."""
    im = read(folder / "photo.jpg")
    hsv = cv.cvtColor(im, cv.COLOR_BGR2HSV)
    white = cv.inRange(hsv, (0, 0, 160), (180, 80, 255))
    segs = cv.HoughLinesP(
        white, 1, np.pi / 360, 45, minLineLength=int(im.shape[1] * 0.12), maxLineGap=18
    )
    if segs is None or len(segs) < 4:
        raise ValueError("Need all four visible white boundary lines.")
    hull = cv.convexHull(segs.reshape(-1, 2))
    quad = None
    for eps in np.linspace(0.008, 0.09, 40):
        p = cv.approxPolyDP(hull, eps * cv.arcLength(hull, True), True)
        if len(p) == 4:
            quad = order(p)
            break
    if quad is None:
        raise ValueError("Could not match outer court rectangle.")
    lines = []
    for a, b in zip(quad, np.roll(quad, -1, axis=0)):
        tangent = (b - a) / np.linalg.norm(b - a)
        normal = np.array([-tangent[1], tangent[0]])
        candidates = []
        for seg in segs.reshape(-1, 2, 2):
            if np.max(abs((seg - a) @ normal)) < max(8, 0.02 * im.shape[0]):
                candidates.extend(seg)
        if len(candidates) < 2:
            raise ValueError("Boundary lacks Hough support.")
        vx, vy, x, y = cv.fitLine(
            np.float32(candidates), cv.DIST_L2, 0, 0.01, 0.01
        ).ravel()
        lines.append(np.array([-vy, vx, vy * x - vx * y]))
    intersections = []
    for i in range(4):
        pt = np.cross(lines[i - 1], lines[i])
        if abs(pt[2]) < 1e-6:
            raise ValueError("Boundary intersection at infinity.")
        intersections.append(pt[:2] / pt[2])
    q = np.float32(intersections)
    size = (640, 320)
    H = cv.getPerspectiveTransform(q, corners(*size))
    top = cv.warpPerspective(im, H, size)
    cfg = config(folder)
    projected = None
    if cfg.get("player_px") is not None:
        uv = cv.perspectiveTransform(np.float32([[cfg["player_px"]]]), H)[0, 0]
        cv.circle(top, tuple(np.rint(uv).astype(int)), 8, (75, 215, 255), -1)
        label(top, "P", tuple(np.rint(uv + [11, 4]).astype(int)))
        projected = (uv / np.float32([639, 319])).round(4).tolist()
    write(out / "preview.jpg", top)
    cv.polylines(im, [q.astype(int)], True, (60, 240, 200), 2)
    write(out / "boundary.jpg", im)
    return dict(
        hough_segments=len(segs),
        outer_corners_px=q.tolist(),
        player_fraction_xy=projected,
    )
