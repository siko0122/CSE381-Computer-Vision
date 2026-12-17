import cv2 as cv
import numpy as np
from common import read, write, config


def stages(raw, black, white, gamma):
    if raw.ndim != 2 or raw.dtype not in [np.uint8, np.uint16]:
        raise ValueError("Upload a single-channel 8-bit or 16-bit RGGB image.")
    if not white > black >= 0 or gamma <= 0:
        raise ValueError("White level must exceed black level; gamma must be positive.")
    norm = np.clip((raw.astype(np.float32) - black) / (white - black), 0, 1)
    mosaic = np.uint16(norm * 65535)
    # The full four-letter name explicitly identifies the top-left red pixel.
    linear = cv.cvtColor(mosaic, cv.COLOR_BayerRGGB2BGR).astype(np.float32) / 65535
    means = linear.reshape(-1, 3).mean(axis=0)
    gains = np.clip(means[1] / np.maximum(means, 0.0001), 0.5, 2)
    balanced = np.clip(linear * gains, 0, 1)
    return [
        np.uint8(norm * 255),
        np.uint8(linear * 255),
        np.uint8(balanced * 255),
        np.uint8((balanced ** (1 / gamma)) * 255),
    ], gains


def process(folder, out):
    """Render four stages of a Bayer image signal processor."""
    cfg = config(folder)
    images, gains = stages(
        read(folder / "bayer.png", cv.IMREAD_UNCHANGED),
        cfg["black"],
        cfg["white"],
        cfg["gamma"],
    )
    for i, img in enumerate(images):
        write(out / f"stage-{i + 1}.png", img)
    write(out / "preview.jpg", images[-1])
    return dict(
        sensor_pattern="RGGB",
        stages=len(images),
        bgr_gains=gains.round(3).tolist(),
        gamma=cfg["gamma"],
    )
