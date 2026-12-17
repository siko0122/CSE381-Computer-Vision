"""Small I/O and geometry functions used by this standalone repository."""

import json

import cv2 as cv

import numpy as np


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


def frames(path):
    cap = cv.VideoCapture(str(path))
    if not cap.isOpened():
        raise ValueError(f"Cannot open {path}")
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            yield frame
    finally:
        cap.release()


def video_writer(path, frame, fps):
    w = cv.VideoWriter(
        str(path), cv.VideoWriter_fourcc(*"MJPG"), fps, (frame.shape[1], frame.shape[0])
    )
    if not w.isOpened():
        raise OSError(f"Cannot create {path}")
    return w


def fps_of(path):
    cap = cv.VideoCapture(str(path))
    try:
        return cap.get(cv.CAP_PROP_FPS) or 12.0
    finally:
        cap.release()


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
