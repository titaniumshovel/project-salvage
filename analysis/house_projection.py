"""Illustration check with assumed camera settings. NumPy + SciPy.
Use this with analysis/Pilothouse.json. Optional second argument names a
file for the Blender camera inputs. The source photos need not be copied.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

# Coordinates in model feet. Screen right is -Y in an unrotated bow view,
# down is -Z and away from that camera is +X.
# The hypothetical wall at x = -5.33 narrows as height increases.
INITIAL = [2.04, 1.57, 1.33, 1.51, 1.32, 3.48, -3.62]
REVISED = [1.68, 1.45, 1.13, 1.26, 1.06, 3.24, -3.975]
VIEWS = [
    (
        "pilotwide",
        [1000, 564],
        [455, 68],
        [-1.7, -2, 14, 630, -2, -21, 5],
        [-8, -8, 5, 230, -38, -51, -22],
        [5, 6, 40, 1390, 32, 3, 23],
    ),
    (
        "pilotfront",
        [600, 338],
        [294, 5],
        [0, -0.99, 10, 360, -2, 25, 11],
        [-8, -8, 4, 153, -38, -4, -22],
        [6, 5, 33, 970, 32, 55, 35],
    ),
]
TRANSFORM = np.array([[0, -1, 0], [0, 0, -1], [1, 0, 0]])
ORIGIN = np.array([-5.33, 0, 6.49])


def corners(shape):
    w, c, h, outer_w, outer_h, y0, x1 = shape
    u = np.array([-1, 1, 1, -1]) * 0.5
    v = np.array([-1, -1, 1, 1]) * 0.5
    out = []
    angle = np.arctan2(x1 + 5.25, 5.28 - y0)
    for side, outer in [(-1, True), (-1, False), (1, False), (1, True)]:
        if outer:
            y = -(side * (y0 + 5.28) * 0.5 + u * outer_w * np.cos(angle))
            z = 6.49 - outer_h * v
            x = (-5.25 + x1) * 0.5 + u * side * outer_w * np.sin(angle)
        else:
            y = -(side * c + u * w)
            z = 6.49 - h * v
            x = np.full_like(z, -5.33)
        out.append(np.stack([x * (1 - 0.006 * z), y * (1 - 0.006 * z), z], axis=-1))
    return np.array(out)


def extrinsic(camera):
    return Rotation.from_euler("xyz", camera[4:], degrees=True).as_matrix() @ TRANSFORM


def project(pts, camera, res):
    xyz = (pts - ORIGIN) @ extrinsic(camera).T + camera[:3]
    if np.min(xyz[..., 2]) <= 0:
        raise ValueError("Point behind camera")
    return xyz[..., :2] / xyz[..., 2, None] * camera[3] + np.asarray(res) / 2


def fit(xyz, target, index, focal=None, omit=False):
    _, res, _, p, lo, hi = VIEWS[index]
    if index:
        xyz = xyz[1:]

    def residual(cam):
        v = project(xyz, cam, res) - target
        return (v[:-1] if omit else v).ravel()

    def insert(v):
        return np.insert(v, 3, focal) if focal else v

    def select(x):
        return np.delete(x, 3) if focal else x

    result = least_squares(
        lambda v: residual(insert(v)),
        select(p),
        bounds=(select(lo), select(hi)),
        max_nfev=1000,
    )
    if not result.success:
        raise ValueError(result.message)
    cam = insert(result.x)
    predicted = project(xyz, cam, res)
    rms = np.sqrt(np.mean(np.sum((predicted - target) ** 2, axis=-1)))
    return cam, rms, predicted


def run(data):
    render = {}
    for shape in [INITIAL, REVISED]:
        print("First model" if shape == INITIAL else "Revised model")
        for i, (key, res, peak, *_) in enumerate(VIEWS):
            target = np.array(data[key])
            for f in [None, 0.4 * res[0], 0.5 * res[0], 0.6 * res[0]]:
                cam, rms, predicted = fit(corners(shape), target, i, f)
                # Compare both placements in the same pose, with windows only in the fit.
                tip = project(np.array([[-0.81, 0, 9.44], [-4.97, 0, 9.44]]), cam, res)
                offsets = np.linalg.norm(tip - peak, axis=-1)
                print(
                    key,
                    "focal",
                    round(cam[3], 2),
                    "rms",
                    round(rms, 2),
                    "tip pixels",
                    np.round(tip, 1).tolist(),
                    "tip gaps",
                    np.round(offsets, 1),
                )
                print(
                    "Camera above nominal floor",
                    round((ORIGIN - extrinsic(cam).T @ cam[:3])[2] - 0.49, 2),
                )
                if f == 0.5 * res[0]:
                    R = extrinsic(cam)
                    pos = ORIGIN - R.T @ cam[:3]
                    axes = R.T @ np.diag([1, -1, -1])
                    render[key] = dict(
                        position=pos.tolist(),
                        axes=axes.tolist(),
                        resolution=res,
                        pixels=float(cam[3]),
                        predicted=predicted.tolist(),
                    )
        cam, _, pred = fit(
            corners(shape), np.array(data["pilotfront"]), 1, 300, omit=True
        )
        diff = pred[-1] - np.array(data["pilotfront"])[-1]
        print(
            "B3 if omitted from camera fit, center error",
            round(np.linalg.norm(diff.mean(0)), 2),
        )
    return render


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("marks", type=Path)
    cli.add_argument("output", type=Path, nargs="?")
    args = cli.parse_args()
    out = run(json.loads(args.marks.read_text())["frame_corners"])
    if args.output:
        args.output.write_text(json.dumps(out, indent=2) + "\n")
