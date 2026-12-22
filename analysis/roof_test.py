"""Test two positions for a roof feature on a *hypothetical* house.

Use Python 3, NumPy, SciPy, house_projection.py and Pilothouse.json.
Only the window marks are used to estimate the camera poses. The shape
and questions were chosen after seeing these two photographs. Pixel
errors are descriptive and these are not independent validation data.
"""

import json
from itertools import product
from pathlib import Path

import numpy as np
from house_projection import (
    INITIAL,
    ORIGIN,
    REVISED,
    VIEWS,
    corners,
    extrinsic,
    project,
)
from scipy.optimize import least_squares

RATIOS = (0.4, 0.5, 0.6)
LIP, BACK = -4.97, -0.81
Z_TIP = 9.44
BASE = 8.55


def solve_camera(index, xyz, marks, ratio, center_only):
    key, res, _, start, low, high = VIEWS[index]
    target = np.asarray(marks[key], dtype=float)
    model = xyz[index:]
    if center_only:
        start_index = 1 - index
        ii = slice(start_index, start_index + 2)
        model, target = model[ii], target[ii]

    def assemble(values):
        return np.insert(values, 3, res[0] * ratio)

    def residual(values):
        return (project(model, assemble(values), res) - target).ravel()

    x0, lo, hi = [np.delete(v, 3) for v in (start, low, high)]
    ans = least_squares(residual, x0, bounds=(lo, hi), max_nfev=1000)
    if not ans.success:
        raise RuntimeError(ans.message)
    cam = assemble(ans.x)
    height = (ORIGIN - extrinsic(cam).T @ cam[:3])[2]
    return cam, height


def errors(cams, xyz):
    return np.array(
        [
            project(np.array([xyz]), camera, res)[0] - peak
            for camera, (_, res, peak, *_) in zip(cams, VIEWS)
        ]
    )


def adjusted(cams, x):
    # Each setting must work in both photographs simultaneously.
    # Let a rear placement grow tall and shift to either side.
    def residual(yz):
        return errors(cams, [x, *yz]).ravel()

    fit = least_squares(residual, [0, Z_TIP], bounds=([-5, BASE], [5, 20]))
    if not fit.success:
        raise RuntimeError(fit.message)
    return np.linalg.norm(fit.fun.reshape(2, 2), axis=1)


def run():
    marks = json.loads(Path(__file__).with_name("Pilothouse.json").read_text())[
        "frame_corners"
    ]
    for label, shape, center_only in [
        ("Revised, all windows", REVISED, False),
        ("First, all windows", INITIAL, False),
        ("Revised, central pair only", REVISED, True),
    ]:
        print(label)
        settings = {
            (idx, f): solve_camera(idx, corners(shape), marks, f, center_only)
            for idx in range(2)
            for f in RATIOS
        }
        print(" fA   fB     fixed lip    fixed aft    free lip     free aft    cameras")
        for a, b in product(RATIOS, repeat=2):
            chosen = [settings[0, a], settings[1, b]]
            cams = [v[0] for v in chosen]
            heights = [v[1] for v in chosen]
            flags = "below sole" if min(heights) < 0.49 else "above sole"
            fixed = [
                np.linalg.norm(errors(cams, [x, 0, Z_TIP]), axis=1) for x in (LIP, BACK)
            ]
            free = [adjusted(cams, x) for x in (LIP, BACK)]
            values = "  ".join(f"{i:5.1f}/{j:5.1f}" for i, j in fixed + free)
            print(f"{a:4.1f} {b:4.1f}   {values}  {flags}")


if __name__ == "__main__":
    run()
