import csv
import cv2 as cv
import numpy as np
from common import read, write, grey, config, order, label

PAGE = (600, 800)
ANCHORS = np.float32([[40, 40], [560, 40], [560, 760], [40, 760]])
CHOICES = "ABCD"


def centre(q, i):
    return 215 + 80 * i, 165 + 52 * q


def grade(img, key):
    binary = cv.adaptiveThreshold(
        grey(img), 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY_INV, 41, 12
    )
    cs, _ = cv.findContours(binary, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)
    points = []
    for c in cs:
        area = cv.contourArea(c)
        p = cv.approxPolyDP(c, 0.045 * cv.arcLength(c, True), True)
        if (
            len(p) == 4
            and cv.isContourConvex(p)
            and 0.0003 * binary.size < area < 0.009 * binary.size
        ):
            (_, _), (w, h), _ = cv.minAreaRect(c)
            if min(w, h) / max(w, h) > 0.67 and area / (w * h) > 0.84:
                points.append((area, p.reshape(4, 2).mean(axis=0)))
    if len(points) < 4:
        raise ValueError("Four printed corner markers are required.")
    q = order(
        [t[1] for t in sorted(points, key=lambda item: item[0], reverse=True)[:4]]
    )
    flat = cv.warpPerspective(img, cv.getPerspectiveTransform(q, ANCHORS), PAGE)
    g = grey(flat)
    # Use local paper brightness to score the interior of each bubble.
    marks = []
    for n in range(len(key)):
        ratios = []
        for i in range(4):
            x, y = centre(n, i)
            tile = g[y - 13 : y + 14, x - 13 : x + 14]
            yy, xx = np.ogrid[-13:14, -13:14]
            r2 = xx * xx + yy * yy
            paper = np.median(tile[r2 >= 140])
            ratios.append(float((tile[r2 <= 36] < paper - 40).mean()))
        chosen = [i for i, v in enumerate(ratios) if v >= 0.60]
        weak = any(0.20 <= v < 0.60 for v in ratios)
        status = (
            "review"
            if weak or len(chosen) > 1
            else "blank"
            if not chosen
            else CHOICES[chosen[0]]
        )
        marks.append(status)
        label(flat, status, (494, centre(n, 0)[1] + 5), 0.48)
    return flat, marks


def process(folder, out):
    """Grade anonymous sheets, flag uncertain marks and summarize item facility."""
    key = config(folder)["key"]
    if not 1 <= len(key) <= 10 or any(k not in CHOICES for k in key):
        raise ValueError("Supply 1 to 10 single-letter answers, A to D.")
    rows = []
    files = sorted(folder.glob("sheet*.jpg"))
    if not files:
        raise ValueError("No sheet*.jpg inputs")
    for i, p in enumerate(files):
        flat, marks = grade(read(p), key)
        correct = sum(a == b for a, b in zip(marks, key))
        rows.append([p.stem, correct, marks.count("review"), *marks])
        write(out / f"{p.stem}-graded.jpg", flat)
        if i == 0:
            write(out / "preview.jpg", flat)
    with (out / "scores.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "sheet",
                "confirmed_correct",
                "pending_review",
                *[f"Q{i + 1}" for i in range(len(key))],
            ]
        )
        w.writerows(rows)
    items = []
    for i, k in enumerate(key):
        answers = [r[i + 3] for r in rows]
        n = len(answers) - answers.count("review")
        items.append(
            dict(
                question=i + 1,
                graded=n,
                pending=len(answers) - n,
                facility=round(answers.count(k) / n, 3) if n else None,
            )
        )
    return dict(
        sheets=len(rows),
        questions=len(key),
        marked_for_review=sum(r[2] for r in rows),
        items=items,
    )
