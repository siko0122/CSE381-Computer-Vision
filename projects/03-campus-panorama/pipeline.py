import cv2 as cv
import numpy as np
from common import read, write, grey, corners


def process(folder, out):
    """Stitch a left-to-right sequence by matching adjacent images."""
    paths = sorted(folder.glob("view*.jpg"))
    if len(paths) < 3:
        raise ValueError("Supply at least three view*.jpg images in capture order.")
    imgs = [read(p) for p in paths]
    sift = cv.SIFT_create(nfeatures=3500)
    features = [sift.detectAndCompute(grey(im), None) for im in imgs]
    transforms, stats = [np.eye(3)], []
    for i in range(1, len(imgs)):
        kp1, d1 = features[i]
        kp0, d0 = features[i - 1]
        if d0 is None or d1 is None:
            raise ValueError(f"No features in pair {i}")
        pairs = cv.BFMatcher().knnMatch(d1, d0, k=2)
        good = [
            v[0] for v in pairs if len(v) == 2 and v[0].distance < 0.72 * v[1].distance
        ]
        if len(good) < 8:
            raise ValueError(f"Insufficient overlap at pair {i}")
        a = np.float32([kp1[x.queryIdx].pt for x in good])
        b = np.float32([kp0[x.trainIdx].pt for x in good])
        H, mask = cv.findHomography(a, b, cv.RANSAC, 3)
        if H is None or mask.sum() < 8 or mask.mean() < 0.35:
            raise ValueError(f"Unreliable transform at pair {i}")
        transforms.append(transforms[-1] @ H)
        stats.append(dict(matches=len(good), inliers=int(mask.sum())))
    all_corners = np.concatenate(
        [
            cv.perspectiveTransform(corners(*im.shape[1::-1])[None], H)[0]
            for im, H in zip(imgs, transforms)
        ]
    )
    lo = np.floor(all_corners.min(axis=0)).astype(int)
    hi = np.ceil(all_corners.max(axis=0)).astype(int)
    size = tuple(map(int, hi - lo + 1))
    if min(size) < 1 or size[0] * size[1] > 24_000_000:
        raise ValueError("Implausible canvas. Check pair order and overlap.")
    T = np.float64([[1, 0, -lo[0]], [0, 1, -lo[1]], [0, 0, 1]])
    accum = np.zeros((size[1], size[0], 3), np.float32)
    weight = np.zeros(accum.shape[:2], np.float32)
    for im, H in zip(imgs, transforms):
        h, w = im.shape[:2]
        y, x = np.indices((h, w))
        feather = np.minimum.reduce([x + 1, w - x, y + 1, h - y]).astype(np.float32)
        accum += cv.warpPerspective(im * feather[:, :, None], T @ H, size)
        weight += cv.warpPerspective(feather, T @ H, size)
    result = np.uint8(np.clip(accum / np.maximum(weight[:, :, None], 1e-6), 0, 255))
    write(out / "preview.jpg", result)
    return dict(views=len(imgs), pairs=stats, canvas_px=size)
