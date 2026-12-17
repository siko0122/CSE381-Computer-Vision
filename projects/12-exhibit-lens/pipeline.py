import cv2 as cv
import numpy as np
from common import camera, config, frames, video_writer, fps_of, write, grey, label


def process(folder, out):
    """Estimate exhibit-marker poses and attach a label to each recognized exhibit."""
    cfg = config(folder)
    detector = cv.aruco.ArucoDetector(
        cv.aruco.getPredefinedDictionary(cv.aruco.DICT_4X4_50)
    )
    s = cfg["side_mm"] / 2
    obj = np.float32([[-s, s, 0], [s, s, 0], [s, -s, 0], [-s, -s, 0]])
    path = folder / "clip.avi"
    count = seen = 0
    errors = []
    by_id = {}
    writer = None
    try:
        for frame in frames(path):
            if count == 0:
                K, d = camera(folder, frame)
                writer = video_writer(out / "annotated.avi", frame, fps_of(path))
            qs, ids, _ = detector.detectMarkers(grey(frame))
            annotated = False
            for q, ident in zip(qs, [] if ids is None else ids.ravel()):
                title = cfg["exhibits"].get(str(ident))
                if not title:
                    continue
                ok, rv, tv = cv.solvePnP(obj, q[0], K, d, flags=cv.SOLVEPNP_IPPE_SQUARE)
                if not ok or tv[2, 0] <= 0:
                    continue
                proj, _ = cv.projectPoints(obj, rv, tv, K, d)
                errors.append(
                    float(np.sqrt(np.mean(np.sum((proj[:, 0] - q[0]) ** 2, axis=1))))
                )
                anchor, _ = cv.projectPoints(
                    np.float32([[0, s, s * 0.30]]), rv, tv, K, d
                )
                x, y = np.rint(anchor[0, 0]).astype(int)
                cv.polylines(frame, [q[0].astype(int)], True, (96, 214, 167), 2)
                cv.line(
                    frame,
                    tuple(q[0].mean(axis=0).astype(int)),
                    (x, y),
                    (96, 214, 167),
                    2,
                )
                label(
                    frame,
                    title,
                    (
                        int(np.clip(x - 52, 3, max(3, frame.shape[1] - 180))),
                        int(np.clip(y - 8, 20, frame.shape[0] - 5)),
                    ),
                    0.52,
                )
                annotated = True
                by_id[str(ident)] = by_id.get(str(ident), 0) + 1
            if annotated and not seen:
                write(out / "preview.jpg", frame)
            seen += int(annotated)
            count += 1
            writer.write(frame)
    finally:
        if writer is not None:
            writer.release()
    if count == 0:
        raise ValueError("Empty clip")
    if seen == 0:
        write(out / "preview.jpg", frame)
    return dict(
        frames=count,
        anchored_frames=seen,
        observations_by_marker=by_id,
        median_corner_reprojection_px=round(float(np.median(errors)), 3)
        if errors
        else None,
    )
