import cv2 as cv
import numpy as np
from common import frames, fps_of, video_writer, write, grey, label


def measure(frame):
    h, w = frame.shape[:2]
    edges = cv.Canny(cv.GaussianBlur(grey(frame), (5, 5), 0), 45, 135)
    roi = np.zeros_like(edges)
    cv.fillPoly(
        roi,
        [
            np.int32(
                [
                    [w * 0.04, h - 1],
                    [w * 0.43, h * 0.53],
                    [w * 0.57, h * 0.53],
                    [w * 0.96, h - 1],
                ]
            )
        ],
        255,
    )
    edges = cv.bitwise_and(edges, roi)
    segments = cv.HoughLinesP(
        edges, 1, np.pi / 180, 24, minLineLength=int(h * 0.07), maxLineGap=int(h * 0.09)
    )
    groups = [[], []]
    for x1, y1, x2, y2 in [] if segments is None else segments[:, 0]:
        if abs(y2 - y1) < 9:
            continue
        dxdy = (x2 - x1) / (y2 - y1)
        if 0.15 < abs(dxdy) < 2.7:
            side = int(dxdy > 0)
            if ((x1 + x2) / 2 > w / 2) == bool(side):
                groups[side].append(
                    [dxdy * (y - y1) + x1 for y in (h - 1, int(0.58 * h))]
                )
    return [np.median(g, axis=0) if g else None for g in groups], edges


def process(folder, out):
    """Identify two lane boundaries with per-frame detection and short-term smoothing."""
    path = folder / "clip.avi"
    last = [None, None]
    missed = [0, 0]
    writer = None
    count = paired = 0
    try:
        for frame in frames(path):
            pts, edges = measure(frame)
            h, w = frame.shape[:2]
            paired += int(all(p is not None for p in pts))
            for i, p in enumerate(pts):
                missed[i] = missed[i] + 1 if p is None else 0
                if p is not None:
                    last[i] = p if last[i] is None else 0.7 * last[i] + 0.3 * p
                if missed[i] > 4:
                    last[i] = None
                if last[i] is not None:
                    xb, xt = last[i].astype(int)
                    cv.line(frame, (xb, h - 1), (xt, int(0.58 * h)), (75, 230, 160), 4)
            label(frame, "Ring Road  |  lane estimates", (16, 30))
            if writer is None:
                writer = video_writer(out / "annotated.avi", frame, fps_of(path))
            writer.write(frame)
            if count == 0:
                write(out / "preview.jpg", frame)
                write(out / "roi-edges.png", edges)
            count += 1
    finally:
        if writer is not None:
            writer.release()
    if not count:
        raise ValueError("Empty clip")
    return dict(
        frames=count,
        paired_raw_detections=paired,
        coverage_pct=round(100 * paired / count, 1),
    )
