"""Pixel checks on the published NOAA guide. AI analysis, no human verification.
Usage: python analysis/check_sheet.py PATH_TO_ORIGINAL_PDF
Requires Poppler's pdftoppm, NumPy and SciPy. Only numbers are emitted.
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

EXPECTED = "5141d09d09df47eed069cb98e640f6ea4b1f0eb636f67a432df301b963b1ec5c"
# Fixed search regions in the 216 dpi crop. Corners are half-open.
BOXES = {
    "stern": (580, 35, 825, 300),
    "hull": (315, 185, 585, 590),
    "wheelhouse": (45, 720, 305, 930),
    "reel": (950, 415, 1045, 510),
    "moor": (135, 210, 248, 300),
}


def detect(path, scale):
    data = subprocess.check_output(
        ["pdftoppm", "-f", "2", "-l", "2", "-singlefile", "-r", str(72 * scale), str(path)]
    )
    tag, size, white, rgb = data.split(b"\n", 3)
    assert tag == b"P6" and white == b"255"
    w, h = map(int, size.split())
    image = np.frombuffer(rgb, np.uint8).reshape(h, w, 3)
    crop = image[int(h * 0.01) : int(h * 0.41), int(w * 0.405) : int(w * 0.99)]
    r, g, b = np.moveaxis(crop, 2, 0)
    ink = (crop.mean(2) < 160) & ~((r > 180) & (g > 180) & (b < 120))
    clouds, summary = {}, {}
    for name, box in BOXES.items():
        left, top, right, bottom = [int(x * scale / 3) for x in box]
        y, x = np.where(ink[top:bottom, left:right])
        q = np.column_stack((left + x, top + y))
        clouds[name] = q
        summary[name] = {
            "center": ((q.min(0) + q.max(0)) / 2).tolist(),
            "min": q.min(0).tolist(),
            "max": q.max(0).tolist(),
        }
    return crop.mean(2) < 128, clouds, summary


def check(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != EXPECTED:
        raise ValueError(
            "Use the two-page original linked in notes/photo-review.md. Check the edition first."
        )
    _, _, small = detect(path, 3)
    ink, p, large = detect(path, 4)
    bar = {}
    for row in (1142, 1153):
        s = ink[row, 880:1030]
        bar[row] = (np.flatnonzero(s[:-1] != s[1:]) + 880.5).tolist()
    ticks = bar[1153]
    assert len(ticks) == 6, "Check the rendered bar for a different Poppler result."
    # The last block is filled, so there is no separate right inner transition.
    # Repeat the earlier convention for dark pixel centers and the border.
    left, right = bar[1142]
    outer_center_gap = right - left - 1
    span = outer_center_gap - 2  # assume two pixels of border in the span
    assert 102 <= span <= 107
    # Closest dark pixels can be hatching or labels. Never survey ranges.
    distances = []
    for left, right in [
        ("stern", "hull"),
        ("hull", "wheelhouse"),
        ("hull", "moor"),
        ("stern", "reel"),
    ]:
        a, b = p[left], p[right]
        delta = np.maximum(np.maximum(a.min(0) - b.max(0), b.min(0) - a.max(0)), 0)
        dist = cKDTree(a).query(b)[0].min()
        distances.append(
            {
                "pair": [left, right],
                "box_gap_xy_px": delta.tolist(),
                "box_gap_ft": round(float(np.linalg.norm(delta) * 8 / span), 2),
                "closest_ink_ft": round(float(dist * 8 / span), 2),
            }
        )
    return {
        "status": "AI analysis of drawing only. No human verification.",
        "sheet_sha256": EXPECTED,
        "boxes_216dpi": small,
        "boxes_288dpi": large,
        "bar_transitions_px": bar,
        "outer_dark_center_gap_px": outer_center_gap,
        "bar_span_px": span,
        "illustrative_distances": distances,
    }


if __name__ == "__main__":
    print(json.dumps(check(Path(sys.argv[1])), indent=2))
