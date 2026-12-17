"""Create original, deterministic teaching scenes with separate ground truth."""

from pathlib import Path
import json, sys, math
import cv2 as cv
import numpy as np
from PIL import Image

ROOT = (
    Path(sys.argv[1])
    if len(sys.argv) > 1
    else Path(__file__).resolve().parents[1] / "projects"
)
PROJECTS = sorted(p for p in ROOT.iterdir() if p.is_dir())
rng = np.random.default_rng(381)


def dest(n):
    p = PROJECTS[n - 1] / "sample"
    p.mkdir(exist_ok=True)
    return p


def imsave(p, a):
    assert cv.imwrite(str(p), a)


def dump(p, v):
    p.write_text(json.dumps(v, indent=2) + "\n")


def canvas(w, h, col):
    a = np.empty((h, w, 3), np.uint8)
    a[:] = col
    return a


def txt(im, s, xy, scale=0.65, color=(42, 55, 57), width=1):
    cv.putText(im, s, xy, cv.FONT_HERSHEY_SIMPLEX, scale, color, width, cv.LINE_AA)


def pointbox(w, h):
    return np.float32([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]])


def onto(base, item, q):
    h, w = item.shape[:2]
    H = cv.getPerspectiveTransform(pointbox(w, h), np.float32(q))
    layer = cv.warpPerspective(item, H, base.shape[1::-1])
    mask = cv.warpPerspective(np.full((h, w), 255, np.uint8), H, base.shape[1::-1])
    base[mask > 127] = layer[mask > 127]


def tag(note="FIELD NOTES"):
    im = canvas(520, 660, (238, 242, 241))
    cv.rectangle(im, (25, 22), (495, 28), (93, 149, 108), -1)
    txt(im, "FAYOUM / FIELD ARCHIVE", (32, 62), 0.65)
    txt(im, note, (30, 121), 1.22, (51, 79, 55), 2)
    txt(im, "Plate 03    |    Observation log", (34, 160), 0.61)
    for i, s in enumerate(
        [
            "Record the horizon before measuring.",
            "Use the rim as a reference plane.",
            "Sketch the shoreline at low water.",
            "Compare the repeated observations.",
        ]
    ):
        txt(im, s, (34, 213 + 33 * i), 0.61)
    for y in range(388, 610, 31):
        cv.line(im, (34, y), (478, y), (169, 184, 174), 1)
    for x in range(34, 479, 37):
        cv.line(im, (x, 380), (x, 610), (202, 212, 205), 1)
    wave = np.int32(
        [
            [x, round(505 + 38 * np.sin(x / 60) + 14 * np.cos(x / 22))]
            for x in range(35, 479)
        ]
    )
    cv.polylines(im, [wave], False, (79, 126, 58), 3)
    txt(im, "WADI STUDY SERIES     /     01", (32, 635), 0.45)
    return im


p = dest(1)
q = [[140, 64], [560, 94], [521, 590], [95, 544]]
bg = canvas(680, 640, (50, 62, 65))
onto(bg, tag(), q)
imsave(p / "photo.jpg", bg)
dump(p / "truth.json", dict(corners_px=q))


def makeclip(p, seq, fps=12):
    it = iter(seq)
    im = next(it)
    wr = cv.VideoWriter(str(p), cv.VideoWriter_fourcc(*"MJPG"), fps, im.shape[1::-1])
    assert wr.isOpened()
    wr.write(im)
    for im in it:
        wr.write(im)
    wr.release()


p = dest(2)


def road(t):
    w, h = 640, 360
    im = canvas(w, h, (199, 193, 166))
    cv.circle(im, (521, 66), 28, (148, 205, 242), -1)
    for x in range(0, 640, 42):
        cv.rectangle(im, (x, 132 - (x * 7) % 45), (x + 38, 166), (154, 153, 143), -1)
    cv.fillPoly(
        im,
        [np.int32([[0, h], [0, 259], [299, 163], [347, 163], [639, 256], [639, h]])],
        (60, 65, 69),
    )
    shift = round(9 * math.sin(t / 8))
    for bottom, top in [(119, 302), (525, 342)]:
        cv.line(
            im, (bottom + shift, h), (top + shift, 165), (211, 230, 239), 5, cv.LINE_AA
        )
    for j in range(4):
        y = (t * 4 + j * 59) % 190 + 169
        cv.line(im, (323 + shift, y), (322 + shift, y + 14), (163, 180, 192), 2)
    txt(im, "RING ROAD   /   DAY STUDY", (16, 28), 0.52)
    return im


makeclip(p / "clip.avi", (road(t) for t in range(36)))
dump(p / "truth.json", dict(frames_with_two_visible_lanes=36))
p = dest(3)
im = canvas(1160, 350, (195, 216, 222))
for x in range(0, 1160, 105):
    cv.circle(im, (x, 89 + (x % 37)), 76, (180, 201, 211), -1)
cv.rectangle(im, (0, 133), (1160, 276), (138, 184, 204), -1)
for block in range(14):
    x = block * 86
    col = (
        int(rng.integers(100, 151)),
        int(rng.integers(155, 187)),
        int(rng.integers(189, 227)),
    )
    cv.rectangle(im, (x, 113 + block % 4 * 5), (x + 82, 268), col, -1)
    txt(im, f"HALL {block + 1:02}", (x + 3, 149), 0.38)
    for i in range(4):
        for j in range(3):
            xx = x + 4 + 20 * i
            yy = 159 + 29 * j
            cv.rectangle(im, (xx, yy), (xx + 12, yy + 17), (75, 86, 78), -1)
            cv.line(im, (xx + 2, yy + 2), (xx + 9, yy + 12), (140, 149, 140), 1)
cv.rectangle(im, (0, 277), (1159, 349), (87, 107, 99), -1)
for _ in range(2300):
    x = int(rng.integers(0, 1160))
    y = int(rng.integers(0, 350))
    shade = int(rng.integers(-50, 50))
    cv.circle(
        im,
        (x, y),
        int(rng.integers(1, 3)),
        tuple(map(int, np.clip(im[y, x].astype(int) + shade, 0, 255))),
        -1,
    )
for i, x in enumerate((0, 305, 610)):
    imsave(p / f"view{i + 1:02}.jpg", im[:, x : x + 550])
dump(p / "truth.json", dict(canvas_px=[1160, 350], step_px=305))
p = dest(4)
im = canvas(720, 420, (57, 75, 79))
ref = [[28, 24], [128, 24], [128, 124], [28, 124]]
cv.fillPoly(im, [np.int32(ref)], (236, 235, 220))
txt(im, "20 mm", (41, 79), 0.6)
truth = []
for x, y, v, mm in [
    (254, 103, 100, 25),
    (427, 101, 50, 23),
    (606, 119, 25, 21),
    (152, 292, 25, 21),
    (345, 285, 100, 25),
    (555, 293, 50, 23),
]:
    r = round(mm * 2.5)
    metal = (126, 174, 193) if v == 50 else (177, 190, 192)
    cv.circle(im, (x, y), r, metal, -1, cv.LINE_AA)
    if v == 100:
        cv.circle(im, (x, y), int(r * 0.70), (88, 162, 190), -1, cv.LINE_AA)
    txt(im, str(v), (x - 18, y + 6), 0.55, (86, 103, 106))
    truth.append(v)
imsave(p / "photo.jpg", im)
dump(
    p / "config.json",
    dict(
        reference_corners=ref,
        reference_side_mm=20,
        diameters_mm=[21, 23, 25],
        values_piastres=[25, 50, 100],
        tolerance_mm=0.95,
    ),
)
dump(p / "truth.json", dict(piastres=truth, total_egp=sum(truth) / 100))
p = dest(5)
page = canvas(600, 800, (252, 252, 252))
for x, y in [(40, 40), (560, 40), (560, 760), (40, 760)]:
    cv.rectangle(page, (x - 13, y - 13), (x + 13, y + 13), (15, 15, 15), -1)
txt(page, "MARKROOM", (91, 71), 1.05, (30, 62, 54), 2)
txt(page, "Anonymous response sheet   /   10 items", (91, 101), 0.51)
for j, letter in enumerate("ABCD"):
    txt(page, letter, (209 + 80 * j, 135), 0.6)
for i in range(10):
    y = 165 + 52 * i
    txt(page, f"Q{i + 1:02}", (77, y + 6), 0.65)
    for j in range(4):
        cv.circle(page, (215 + 80 * j, y), 10, (48, 48, 48), 2, cv.LINE_AA)
txt(page, "Fill one circle completely per question.", (95, 709), 0.52)
Image.fromarray(page[:, :, ::-1]).save(
    PROJECTS[4] / "blank-sheet.pdf", "PDF", resolution=85
)
key = "ACDBBACDAB"
dump(p / "config.json", dict(key=key))
answers = {}
for idx in range(12):
    marks = list(key)
    marks[(idx + 2) % 10] = "ABCD"[idx % 4]
    if idx in (2, 7, 11):
        marks[idx % 10] = "review"
    if idx in (4, 9):
        marks[(idx + 3) % 10] = "blank"
    sheet = page.copy()
    for n, a in enumerate(marks):
        for j in [0, 2] if a == "review" else [] if a == "blank" else ["ABCD".index(a)]:
            cv.circle(
                sheet, (215 + 80 * j, 165 + 52 * n), 8, (37, 37, 37), -1, cv.LINE_AA
            )
    frame = canvas(690, 875, (124, 132, 137))
    q = np.float32([[44, 38], [635, 46], [645, 837], [38, 820]]) + rng.integers(
        -13, 14, (4, 2)
    )
    onto(frame, sheet, q)
    name = f"sheet{idx + 1:02}"
    imsave(p / (name + ".jpg"), frame)
    answers[name] = marks
dump(p / "truth.json", answers)
p = dest(6)
court = canvas(640, 320, (88, 135, 75))
cv.rectangle(court, (3, 3), (636, 316), (244, 244, 244), 5)
cv.line(court, (320, 4), (320, 315), (232, 236, 235), 3)
cv.circle(court, (319, 159), 50, (235, 235, 235), 3)
for x in [2, 552]:
    cv.rectangle(court, (x, 92), (x + 85, 224), (233, 233, 233), 3)
q = [[150, 95], [554, 86], [645, 352], [54, 353]]
im = canvas(710, 405, (57, 80, 73))
onto(im, court, q)
H = cv.getPerspectiveTransform(pointbox(640, 320), np.float32(q))
player = cv.perspectiveTransform(np.float32([[[387, 196]]]), H)[0, 0]
cv.circle(im, tuple(player.astype(int)), 6, (87, 133, 204), -1)
imsave(p / "photo.jpg", im)
dump(p / "config.json", dict(player_px=player.tolist()))
dump(
    p / "truth.json",
    dict(player_fraction_xy=[387 / 639, 196 / 319], outer_corners_px=q),
)


def cam(p, w, h, f=680):
    K = [[f, 0, w / 2], [0, f, h / 2], [0, 0, 1]]
    dump(
        p / "camera.json",
        dict(
            size=[w, h],
            K=K,
            dist=[0, 0, 0, 0, 0],
            source="Known simulated pinhole camera",
        ),
    )
    return np.float64(K)


p = dest(7)
cam(p, 640, 360)
bays = [
    [[x, y], [x + 118, y], [x + 118, y + 100], [x, y + 100]]
    for y in (52, 203)
    for x in (34, 182, 330, 478)
]
dump(p / "config.json", dict(bays=bays, edge_fraction=0.037))
states = []


def parking(t):
    im = canvas(640, 360, (73, 79, 79))
    occupied = [1, 5] if t < 12 else [1, 3, 5, 7] if t < 27 else [3, 7]
    states.append([int(i in occupied) for i in range(8)])
    for i, q in enumerate(bays):
        x, y = q[0]
        cv.polylines(im, [np.int32(q)], True, (175, 184, 182), 2)
        if i in occupied:
            col = ((169, 108, 77), (94, 164, 184), (126, 130, 179))[i % 3]
            cv.rectangle(im, (x + 29, y + 12), (x + 88, y + 88), col, -1)
            cv.rectangle(im, (x + 34, y + 28), (x + 82, y + 44), (35, 42, 40), -1)
            cv.rectangle(im, (x + 34, y + 67), (x + 82, y + 76), (43, 47, 45), -1)
            cv.line(im, (x + 32, y + 22), (x + 83, y + 22), (186, 203, 193), 2)
    return im


makeclip(p / "clip.avi", (parking(i) for i in range(40)))
dump(p / "truth.json", dict(bay_states=states))
p = dest(8)
cam(p, 720, 440)
aruco = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_4X4_50)


def ar(n, size):
    return cv.cvtColor(cv.aruco.generateImageMarker(aruco, n, size), cv.COLOR_GRAY2BGR)


im = canvas(720, 440, (222, 224, 220))
im[45:146, 35:136] = ar(8, 101)
fruits = [(230, 165, 51, 33, 15), (373, 277, 70, 41, -12), (553, 159, 60, 54, 0)]
for i, (x, y, rx, ry, angle) in enumerate(fruits):
    cv.ellipse(
        im,
        (x, y),
        (rx, ry),
        angle,
        0,
        360,
        [(55, 96, 183), (52, 92, 169), (54, 117, 205)][i],
        -1,
        cv.LINE_AA,
    )
    cv.ellipse(
        im,
        (x - rx // 4, y - ry // 3),
        (rx // 4, ry // 6),
        angle - 20,
        0,
        360,
        (98, 141, 213),
        -1,
    )
imsave(p / "photo.jpg", im)
dump(p / "config.json", dict(marker_id=8, marker_mm=40))
dump(
    p / "truth.json",
    dict(axes_mm=[[2 * rx * 0.4, 2 * ry * 0.4] for x, y, rx, ry, a in fruits]),
)
imsave(
    PROJECTS[7] / "marker-8.png",
    cv.copyMakeBorder(
        ar(8, 400), 80, 80, 80, 80, cv.BORDER_CONSTANT, value=(255, 255, 255)
    ),
)
p = dest(9)
card = canvas(570, 320, (232, 232, 223))
txt(card, "OASIS", (34, 71), 1.6, (55, 89, 60), 3)
txt(card, "BAGGAGE   /   FIELD GROUP", (35, 116), 0.75)
txt(card, "FYM   >   MED", (34, 193), 1.3, (56, 75, 64), 3)
txt(card, "DEMO TAG     0381 - 09", (35, 258), 0.72)
for x in range(397, 528, 6):
    cv.line(card, (x, 150), (x, 261), (35, 40, 38), 1 + x % 3)
t = np.linspace(0.48, 1.1, 570)
card = np.uint8(np.clip(card * t[None, :, None] * [0.9, 1.0, 1.05], 0, 255))
im = canvas(690, 430, (39, 47, 48))
onto(im, card, [[59, 63], [613, 36], [647, 354], [91, 392]])
imsave(p / "photo.jpg", im)
p = dest(10)
x = np.linspace(0, 1, 680)[None, :]
y = np.linspace(0, 1, 370)[:, None]
radiance = (0.025 + 4.5 * x**2) * (1 + 0.28 * np.sin(72 * x) * np.cos(21 * y))
scene = np.stack(
    [radiance * (0.54 + 0.24 * y), radiance * (0.73 + 0.12 * y), radiance * 0.99],
    axis=-1,
)
for i in range(5):
    xx = 55 + i * 122
    scene[165:315, xx : xx + 82] *= 0.35
    for k in range(4):
        scene[195:260, xx + 8 + 18 * k : xx + 14 + 18 * k] *= 0.18
ex = []
for i, t in enumerate([0.12, 0.65, 3.2]):
    name = f"ev{i + 1}.png"
    imsave(p / name, np.uint8(np.clip(scene * t, 0, 1) ** (1 / 2.2) * 255 + 0.5))
    ex.append(dict(file=name, seconds=t))
dump(p / "config.json", dict(exposures=ex, gamma=2.2))
p = dest(11)
# Start with display colours, synthesize a linear sensor with black offset and a colour cast.
im = canvas(560, 330, (179, 192, 193))
for j, col in enumerate(
    [
        (89, 116, 179),
        (126, 171, 161),
        (69, 110, 83),
        (187, 159, 103),
        (165, 102, 132),
        (94, 158, 183),
    ]
):
    x = 30 + 84 * j
    cv.rectangle(im, (x, 42), (x + 65, 212), col, -1)
    cv.circle(im, (x + 31, 123), 24, tuple(int(0.55 * v) for v in col), -1)
for j in range(12):
    v = 22 + 19 * j
    cv.rectangle(im, (31 + 42 * j, 244), (70 + 42 * j, 286), (v, v, v), -1)
lin = (im / 255.0) ** 2.2 * [0.74, 1.0, 1.28]
raw = np.zeros(im.shape[:2])
for row, col, k in [(0, 0, 2), (0, 1, 1), (1, 0, 1), (1, 1, 0)]:
    raw[row::2, col::2] = lin[row::2, col::2, k]
imsave(p / "bayer.png", np.uint16(64 + 4031 * np.clip(raw, 0, 1)))
dump(p / "config.json", dict(black=64, white=4095, gamma=2.2))
p = dest(12)
K = cam(p, 640, 380, 620)
exhibits = {"3": "Pottery archive", "14": "Lake survey"}
dump(p / "config.json", dict(side_mm=70, exhibits=exhibits))
for n in (3, 14):
    imsave(
        PROJECTS[11] / f"marker-{n}.png",
        cv.copyMakeBorder(
            ar(n, 400), 80, 80, 80, 80, cv.BORDER_CONSTANT, value=(255, 255, 255)
        ),
    )
obj = np.float32([[-35, 35, 0], [35, 35, 0], [35, -35, 0], [-35, -35, 0]])


def exhibit(t):
    im = canvas(640, 380, (155, 184, 185))
    cv.rectangle(im, (18, 44), (620, 340), (199, 216, 209), -1)
    txt(im, "FAYOUM FIELD COLLECTION", (44, 84), 0.80)
    for i, n in enumerate((3, 14)):
        tex = ar(n, 160)
        rv = np.float64(
            [3.02 + 0.08 * math.sin(t / 8), 0.07 * math.cos(t / 10), 0.06 * (-1) ** i]
        )
        tv = np.float64(
            [-62 + 125 * i + 5 * math.sin(t / 9), 8, 350 + 20 * i + 8 * math.cos(t / 6)]
        )
        q, _ = cv.projectPoints(obj, rv, tv, K, np.zeros(5))
        pts = q[:, 0]
        cv.fillConvexPoly(
            im,
            np.rint((pts - pts.mean(0)) * 1.20 + pts.mean(0)).astype(int),
            (245, 246, 243),
        )
        onto(im, tex, pts)
    return im


makeclip(p / "clip.avi", (exhibit(t) for t in range(32)))
dump(p / "truth.json", dict(frames=32, expected_ids=[3, 14]))

# Printable flat chessboard usable by the three calibrated projects.
board = canvas(1100, 800, (255, 255, 255))
for yy in range(7):
    for xx in range(10):
        if (xx + yy) % 2 == 0:
            board[50 + 100 * yy : 150 + 100 * yy, 50 + 100 * xx : 150 + 100 * xx] = 0
for idx in [6, 7, 11]:
    imsave(PROJECTS[idx] / "chessboard.png", board)
