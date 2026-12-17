import cv2 as cv
import numpy as np
from common import read, write, find_page, rectify, grey


def process(folder, out):
    """Recover a flat luggage label under mixed illumination."""
    im = read(folder / "photo.jpg")
    flat = rectify(im, find_page(im))
    means = flat.reshape(-1, 3).mean(axis=0)
    gains = np.clip(means.mean() / np.maximum(means, 1), 0.6, 1.8)
    balanced = np.uint8(np.clip(flat * gains, 0, 255))
    lab = cv.cvtColor(balanced, cv.COLOR_BGR2LAB)
    lum = lab[:, :, 0]
    lighting = cv.GaussianBlur(lum, (0, 0), max(6, min(lum.shape) * 0.09))
    normalized = cv.divide(lum, np.maximum(lighting, 1), scale=205)
    lab[:, :, 0] = cv.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(normalized)
    clean = cv.cvtColor(lab, cv.COLOR_LAB2BGR)
    write(out / "preview.jpg", clean)
    write(out / "rectified.jpg", flat)

    def spread(img):
        tile_medians = [
            np.median(x)
            for row in np.array_split(grey(img), 4, axis=0)
            for x in np.array_split(row, 6, axis=1)
        ]
        return round(float(np.std(tile_medians)), 2)

    return dict(
        tile_median_sd_before=spread(flat),
        tile_median_sd_after=spread(clean),
        bgr_white_balance_gains=gains.round(3).tolist(),
    )
