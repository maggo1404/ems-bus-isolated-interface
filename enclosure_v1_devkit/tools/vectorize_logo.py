"""Vectorise assets/blackswan.jpeg into polygons (mm) for the lid engraving.

Black = engraved. White gaps narrower than MIN_FEATURE_MM are closed (they would not print);
black strokes are kept as drawn (about 0.75 mm at 50 mm), only needle tips are rounded. Output: assets/blackswan_lid.json, list of {"outer": [[x, y], ...],
"holes": [[[x, y], ...], ...]}, centred on (0, 0), Y up, content width = SIZE_MM.

Run (needs opencv-python-headless, numpy): python3 tools/vectorize_logo.py [size_mm]
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SIZE_MM = float(sys.argv[1]) if len(sys.argv) > 1 else 50.0
MIN_FEATURE_MM = 0.5          # thinnest stroke and narrowest gap aimed for

img = cv2.imread(str(ROOT / "assets/blackswan.jpeg"), cv2.IMREAD_GRAYSCALE)
black = (img < 128).astype(np.uint8)
ys, xs = np.nonzero(black)
x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
px_mm = SIZE_MM / (x1 - x0)
min_px = MIN_FEATURE_MM / px_mm


def disk(d):
    d = max(1, int(round(d)))
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (d, d))


# 1) the strokes stay as drawn (circuit lines about 9-10 px = 0.75 mm at 50 mm): thickening them
#    merges the swan into the water. Only needle tips are rounded (opening, 7 px).
dist = cv2.distanceTransform(black, cv2.DIST_L2, 5)
ridge = (dist >= cv2.dilate(dist, np.ones((3, 3), np.uint8))) & (dist > 1.5)
stroke = 2 * np.percentile(dist[ridge], 10)
# 2) white gaps narrower than min_px are closed (they would not print), then tips rounded
work = cv2.morphologyEx(black, cv2.MORPH_CLOSE, disk(min_px))
work = cv2.morphologyEx(work, cv2.MORPH_OPEN, disk(7))
# 3) drop specks
n, lab, stats, _ = cv2.connectedComponentsWithStats(work, 8)
for i in range(1, n):
    if stats[i, cv2.CC_STAT_AREA] < (min_px * 1.2) ** 2:
        work[lab == i] = 0

contours, hier = cv2.findContours(work, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2


def to_mm(c):
    c = cv2.approxPolyDP(c, 1.0, True).reshape(-1, 2)
    return [[round((x - cx) * px_mm, 4), round((cy - y) * px_mm, 4)] for x, y in c]


shapes = []
for i, c in enumerate(contours):
    if hier[0][i][3] != -1:
        continue                                   # a hole, handled with its parent
    if cv2.contourArea(c) < (min_px * 1.2) ** 2:
        continue
    holes = []
    j = hier[0][i][2]
    while j != -1:
        if cv2.contourArea(contours[j]) >= (min_px * 1.2) ** 2:
            holes.append(to_mm(contours[j]))
        j = hier[0][j][0]
    outer = to_mm(c)
    if len(outer) >= 3:
        shapes.append({"outer": outer, "holes": [h for h in holes if len(h) >= 3]})

out = ROOT / "assets/blackswan_lid.json"
out.write_text(json.dumps({"size_mm": SIZE_MM, "min_feature_mm": MIN_FEATURE_MM, "shapes": shapes}))
(ROOT / "tmp").mkdir(exist_ok=True)
cv2.imwrite(str(ROOT / "tmp/logo_check.png"), 255 - work * 255)
print(f"{len(shapes)} shapes, {sum(len(s['holes']) for s in shapes)} holes, {px_mm:.4f} mm/px, "
      f"min feature {min_px:.1f} px, thinnest stroke {stroke:.1f} px ({stroke * px_mm:.2f} mm) -> {out}")
