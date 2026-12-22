"""Where would opening 1 fall in photo B? Run with NumPy and SciPy.

Reuse the two house shapes and six camera settings per shape. Never use a mark
on B for opening 1. Coordinates are projected pixels, without any test of
visibility through the hull or the thickness of the window surround.
"""

import csv
import json
import sys
from pathlib import Path

import numpy as np
from house_projection import INITIAL, REVISED, VIEWS, corners, project
from roof_test import RATIOS, solve_camera


def signed_width(quad):
    """Separation of side midpoints, measured across the projected centerline."""
    tl, tr, br, bl = quad
    across = ((tr - tl) + (br - bl)) / 2
    down = ((bl - tl) + (br - tr)) / 2
    # A negative value means that the projected corner order has reversed.
    return np.linalg.det([across, down]) / np.linalg.norm(down)


def fits():
    marks = json.loads(Path(__file__).with_name("Pilothouse.json").read_text())["frame_corners"]
    key, resolution = VIEWS[1][:2]
    right_center = np.mean(marks[key][-1], axis=0)
    for label, shape in (("initial", INITIAL), ("revised", REVISED)):
        xyz = corners(shape)
        for middle_only in (True, False):
            for ratio in RATIOS:
                camera, _ = solve_camera(1, xyz, marks, ratio, middle_only)
                first, second, _, fourth = project(xyz, camera, resolution)
                error = np.linalg.norm(fourth.mean(axis=0) - right_center)
                yield (label, "2+3" if middle_only else "2+3+4", ratio,
                       *first.mean(axis=0), signed_width(first), signed_width(second), error)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("shape", "pose_marks", "focal_over_width", "x1_px", "y1_px",
                     "signed_width1_px", "signed_width2_px", "center_error4_px"))
    for row in fits():
        writer.writerow((*row[:3], *(f"{x:.2f}" for x in row[3:])))
