import cv2 as cv
import numpy as np
from common import config, read, write


def process(folder, out):
    """Linearize a static exposure bracket, estimate scene radiance and tone-map it."""
    cfg = config(folder)
    entries = cfg["exposures"]
    if not 3 <= len(entries) <= 5 or not 0.1 < cfg["gamma"] < 5:
        raise ValueError(
            "Provide three to five registered exposures and a positive camera gamma."
        )
    times = np.float32([e["seconds"] for e in entries])
    if np.any(times <= 0) or len(set(times.tolist())) != len(times):
        raise ValueError("Exposure times must be positive and distinct.")
    imgs = [read(folder / e["file"]) for e in entries]
    if len({im.shape for im in imgs}) != 1:
        raise ValueError("Bracket images must share dimensions.")
    z = np.stack(imgs).astype(np.float32) / 255
    weight = np.minimum(z, 1 - z) * 2
    weight[(z < 0.015) | (z > 0.98)] = 0
    estimates = z ** cfg["gamma"] / times[:, None, None, None]
    total = weight.sum(axis=0)
    fused = (weight * estimates).sum(axis=0) / np.maximum(total, 1e-8)
    # Fully clipped channels fall back to the exposure closest to mid-grey.
    best = np.abs(z - 0.5).argmin(axis=0)[None]
    fallback = np.take_along_axis(estimates, best, axis=0)[0]
    fused = np.where(total > 0, fused, fallback)
    lum = cv.cvtColor(fused, cv.COLOR_BGR2GRAY)
    avg = np.exp(np.mean(np.log(lum + 1e-6)))
    scaled = 0.23 * lum / max(avg, 1e-6)
    white = max(1.0, float(np.percentile(scaled, 99.7)))
    mapped = scaled * (1 + scaled / white**2) / (1 + scaled)
    display = np.uint8(
        255
        * np.clip(fused * (mapped / np.maximum(lum, 1e-6))[:, :, None], 0, 1)
        ** (1 / 2.2)
    )
    write(out / "preview.jpg", display)
    np.save(out / "radiance.npy", fused)
    mid = z[np.argsort(times)[len(times) // 2]]
    clipped = (mid <= 0.015) | (mid >= 0.98)
    recovered = clipped & (total > 0)
    return dict(
        exposures=len(entries),
        middle_clipped_channels=int(clipped.sum()),
        recovered_channels=int(recovered.sum()),
        all_clipped_channels=int((total == 0).sum()),
    )
