import csv
import cv2 as cv
import numpy as np
from common import camera, frames, fps_of, video_writer, write, grey, config, label


def process(folder, out):
    """Classify calibrated parking-bay polygons and log occupancy through a fixed-camera clip."""
    cfg = config(folder)
    path = folder / "clip.avi"
    fps = fps_of(path)
    rows = []
    writer = None
    try:
        for t, frame in enumerate(frames(path)):
            if t == 0:
                K, d = camera(folder, frame)
                masks = []
                polys = [np.int32(p) for p in cfg["bays"]]
                if not polys:
                    raise ValueError("Define at least one bay.")
                for p in polys:
                    mask = np.zeros(frame.shape[:2], np.uint8)
                    cv.fillPoly(mask, [p], 255)
                    mask = cv.erode(mask, np.ones((13, 13), np.uint8)) > 0
                    if not mask.any():
                        raise ValueError("Bay ROI too small or outside image.")
                    masks.append(mask)
                writer = video_writer(out / "annotated.avi", frame, fps)
            frame = cv.undistort(frame, K, d)
            edges = cv.Canny(cv.GaussianBlur(grey(frame), (3, 3), 0), 45, 115) > 0
            density = np.array([edges[m].mean() for m in masks])
            smooth = density if t == 0 else 0.55 * smooth + 0.45 * density
            state = smooth > cfg["edge_fraction"]
            for i, (p, taken) in enumerate(zip(polys, state)):
                col = (77, 127, 225) if taken else (108, 210, 125)
                cv.polylines(frame, [p], True, col, 2)
                label(
                    frame,
                    f"{i + 1} {'FULL' if taken else 'OPEN'}",
                    tuple(p[0] + [4, 20]),
                    0.44,
                )
            writer.write(frame)
            if t == 0 or t % 12 == 0:
                write(out / "preview.jpg", frame)
            rows.append(
                [t, round(t / fps, 3), int(state.sum()), *state.astype(int).tolist()]
            )
    finally:
        if writer is not None:
            writer.release()
    if not rows:
        raise ValueError("Empty clip")
    with (out / "occupancy.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "frame",
                "seconds",
                "occupied",
                *[f"bay_{i + 1}" for i in range(len(masks))],
            ]
        )
        w.writerows(rows)
    return dict(
        frames=len(rows),
        bays=len(masks),
        peak_occupied=max(r[2] for r in rows),
        mean_occupancy_pct=round(100 * np.mean([r[2] for r in rows]) / len(masks), 1),
    )
