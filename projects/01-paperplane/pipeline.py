import cv2 as cv
from common import read, write, grey, find_page, rectify


def process(folder, out):
    """Flatten a photographed page and generate an ink mask."""
    img = read(folder / "photo.jpg")
    q = find_page(img)
    flat = rectify(img, q)
    ink = cv.adaptiveThreshold(
        grey(flat), 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, 31, 12
    )
    write(out / "preview.jpg", ink)
    write(out / "colour.jpg", flat)
    return dict(
        corners_px=q.tolist(),
        scan_size_px=list(flat.shape[1::-1]),
        ink_coverage_pct=round(100 * (ink == 0).mean(), 2),
    )
