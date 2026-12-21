"""Test opening correspondences using the three NOAA / SBNMS photos in this repository.

Run python analysis/compare.py OUTPUT from the repository root.
Pass --controls for a further test against the detached reel photograph.
See notes/photographs.md for the inputs, interpretation and limitations.
"""

import argparse
import csv
import hashlib
import itertools
import json
import subprocess
from pathlib import Path

import numpy as np
import scipy
from scipy import ndimage as nd
from scipy.optimize import least_squares
from scipy.spatial import Delaunay

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "pilotwide": "images/wheelhouse.jpg",
    "pilotfront": "images/detail.jpg",
    "naGear": "images/net-reel.jpg",
}
MANIFEST = {
    item["file"]: item
    for item in json.loads((ROOT / "images/sources.json").read_text())
}
SOURCES = {k: MANIFEST[v] for k, v in FILES.items()}


def read(k):
    p = ROOT / FILES[k]
    if hashlib.sha256(p.read_bytes()).hexdigest() != SOURCES[k]["sha256"]:
        raise ValueError("Review changed image " + k)
    a = subprocess.check_output(["djpeg", "-rgb", str(p)]).split(b"\n", 3)
    w, h = map(int, a[1].split())
    im = np.frombuffer(a[3], np.uint8).reshape(h, w, 3).astype("f")
    return im @ np.array([0.25, 0.55, 0.2], "f")


def pts(im, box, r=1.5, limit=1700):
    dy, dx = np.gradient(nd.gaussian_filter(im, r * 0.67))
    xx, yy, xy = (nd.gaussian_filter(t, 1.5 * r) for t in (dx * dx, dy * dy, dx * dy))
    h = xx * yy - xy * xy - 0.05 * (xx + yy) ** 2
    y, x = np.where((h > 2) & (h == nd.maximum_filter(h, 2 * round(2.3 * r) + 1)))
    p = np.array([x, y]).T
    x0, y0, x1, y1 = box
    keep = (x >= x0) & (x <= x1) & (y >= y0) & (y <= y1)
    return p[keep][(-h[y[keep], x[keep]]).argsort()[:limit]].astype("f")


def describe(im, p, step, mat, side=20, grad=None):
    if grad is None:
        grad = np.gradient(nd.gaussian_filter(im, max(0.8, 0.7 * step)))
    m = side // 4
    y, x = np.mgrid[:side, :side] - (side - 1) / 2
    offset = (np.array([x.ravel(), y.ravel()]).T.astype("f") * step) @ mat.T
    w = (
        np.exp(-(x * x + y * y) / (2 * (side * 0.48) ** 2))
        .reshape(1, -1, 1)
        .astype("f")
    )
    theta = np.arange(8) * np.pi / 4
    dirs = np.array([np.cos(theta), np.sin(theta)], dtype="f")
    ret = []
    for s in range(0, len(p), 256):
        q = p[s : s + 256, None, :] + offset
        gradv = (
            np.stack(
                [
                    nd.map_coordinates(
                        t, q[:, :, ::-1].transpose(2, 0, 1), order=1, mode="mirror"
                    )
                    for t in grad[::-1]
                ],
                axis=-1,
            )
            @ mat
        )
        mag = np.linalg.norm(gradv, axis=2, keepdims=True)
        bins = np.maximum(0, (gradv @ dirs) / (mag + 1e-4)) ** 6 * (w * mag)
        z = bins.reshape(-1, 4, m, 4, m, 8).sum(axis=(2, 4)).reshape(-1, 128)
        z = np.sqrt(z / (z.sum(axis=1, keepdims=True) + 1e-5))
        z = np.minimum(z, 0.24)
        ret.append(z / (np.linalg.norm(z, axis=1, keepdims=True) + 1e-5))
    return np.vstack(ret)


def mutual(da, db, pa, pb):
    d = da @ db.T
    np.arange(len(d))
    j = d.argmax(axis=1)
    idx = j[np.arange(len(j)) == d.argmax(axis=0)[j]]
    a = d.argmax(axis=0)[idx]
    top = d[a, idx].copy()
    # Exclude near-duplicate keypoints within 9 px from second-best choices.
    ma = d[a, :].copy()
    ma[((pb[idx, None, :] - pb[None, :, :]) ** 2).sum(axis=2) < 81] = -1
    mb = d[:, idx].T.copy()
    mb[((pa[a, None, :] - pa[None, :, :]) ** 2).sum(axis=2) < 81] = -1
    alt = np.maximum(ma.max(axis=1), mb.max(axis=1))
    ratio = np.sqrt(np.maximum(0, 1 - top) / np.maximum(1e-6, 1 - alt))
    return np.column_stack([pa[a], pb[idx], top, ratio])


# Centers across full pilothouse region from prior images. Tilt/scale samples span foreshortened and enlarged patches.
def structures(side):
    if side == "east":
        return [
            np.array([[ax, bx], [ay, by]], "f")
            for ax, bx, ay, by in itertools.product(
                [0.35, 0.47, 0.6, 0.75], [0.08, 0.22], [0.04, 0.16, 0.27], [0.57, 0.72]
            )
        ]
    if side == "west":
        return [
            np.array([[ax, bx], [ay, by]], "f")
            for ax, bx, ay, by in itertools.product(
                [1.4, 1.76, 2.2, 2.6], [0.43, 0.68], [-0.24, -0.10, 0.03], [1.0, 1.21]
            )
        ]
    if side == "center":
        return [
            np.array([[ax, bx], [ay, by]], "f")
            for ax, bx, ay, by in itertools.product(
                [0.82, 0.97, 1.19], [0.28, 0.44], [-0.17, -0.02, 0.12], [0.8, 0.97]
            )
        ]


def trial(side, target="pilotwide"):
    # Alternative solution with reciprocal features across a range of patch deformations. No location term.
    f = read("pilotfront")
    w = read(target)
    pa = pts(f, (125, 10, 545, 315), 1.3, 700)
    pb = pts(
        w,
        (130, 53, 699, 482)
        if target == "pilotwide"
        else (23, 23, w.shape[1] - 23, w.shape[0] - 23),
        1.22,
        1180,
    )
    ans = []
    st = structures(side)
    for size in [1.6, 2.4] if side != "east" else [1.6, 2.4, 3.1]:
        da = describe(f, pa, size, np.eye(2, dtype="f"))
        g = np.gradient(
            nd.gaussian_filter(
                w, {"east": 0.5, "center": 0.64, "west": 0.86}[side] * size
            )
        )
        for mat in st:
            db = describe(w, pb, size, mat, grad=g)
            q = mutual(da, db, pa, pb)
            v = q[q[:, 5] < 0.91]
            if len(v):
                ans.append(
                    np.column_stack([v, np.tile([size, *mat.flatten()], (len(v), 1))])
                )
    a = np.vstack(ans)
    return a[a[:, 5].argsort()]


FR = np.array(
    [
        [[194, 94], [245, 96], [226, 146], [181, 136]],
        [[289, 104], [365, 116], [347, 175], [270, 155]],
        [[463, 143], [516, 156], [515, 209], [456, 195]],
    ],
    float,
)
WI = np.array(
    [
        [[175, 156], [246, 150], [239, 199], [180, 204]],
        [[344, 151], [431, 154], [431, 207], [337, 197]],
        [[490, 168], [559, 176], [570, 223], [490, 214]],
        [[625, 199], [646, 211], [657, 248], [627, 233]],
    ],
    float,
)


def basis(z, n):
    u, v = (z - [300, 180]).T / 100
    return np.column_stack(
        [np.ones(len(u)), u, v, u * u, u * v, v * v, u**3, u * u * v, u * v * v, v**3]
    )[:, :n]


def keep(r, th=0.75, tol=10):
    q = []
    p = r[r[:, 5] < th]
    for z in p:
        if (
            q
            and np.min(
                np.linalg.norm((np.array(q)[:, :4] - z[:4]).reshape(-1, 2), axis=1)
            )
            < tol
        ):
            continue
        q.append(z)
    return np.array(q).reshape(-1, 11)


def outside(r, z, extra=1.0, wide=False):
    # For each patch, separate by a normal to at least one edge of each opening. Includes a pixel for bilinear sampling, radius for Gaussian and gradient.
    v = np.roll(z, -1, axis=1) - z
    v /= np.linalg.norm(v, axis=2, keepdims=True)
    normals = v[:, :, ::-1] * [1.0, -1.0]
    xy = r[:, 2:4] if wide else r[:, :2]
    mat = r[:, 7:].reshape(-1, 2, 2) if wide else np.eye(2)[None, :, :]
    dot = np.einsum("aje,rji->raei", normals.transpose(0, 2, 1), mat)
    support = np.abs(dot).sum(axis=-1) * 9.5 * r[:, 6, None, None]
    p = ((xy[:, None, None, :] - z[None, :, :, :]) * normals).sum(axis=-1)
    lim = 4 * (0.86 if wide else 0.7) * r[:, 6] + 2 + extra
    pad = lim[:, None, None] * np.abs(normals).sum(axis=2)[None, :, :]
    return ((p - support - pad).max(axis=-1) > 0).all(axis=-1)


def rounded(p, n=3):
    return np.round(p, n).tolist()


def pixels(r):
    return r[:, :4].astype(int).tolist()


def fit(p, q, n=10):
    # Predict output pixels from input pixels. Coefficients have no physical units.
    X = basis(p, n)
    if np.linalg.matrix_rank(X) < n:
        raise ValueError("Not enough independent constraints")
    u = np.linalg.lstsq(X, q, rcond=None)[0]
    k = least_squares(
        lambda v: (X @ v.reshape(n, 2) - q).ravel(),
        u.ravel(),
        loss="soft_l1",
        f_scale=2,
    )
    if not k.success:
        raise ValueError(k.message)
    return k.x.reshape(n, 2)


def results(r, rev=False, quick=False):
    x, y = r[:, :2], r[:, 2:4]
    src, dst = FR, WI
    if rev:
        x, y, src, dst = y, x, WI, FR
    pts = src.mean(1)
    coeff = fit(x, y)
    centers = basis(pts, 10) @ coeff
    e = np.linalg.norm(basis(x, 10) @ coeff - y, axis=1)
    distances = np.linalg.norm(centers[:, None, :] - dst.mean(1)[None, :, :], axis=2)
    inside = Delaunay(x).find_simplex(pts) >= 0
    ans = {
        "n": len(x),
        "projected": rounded(centers),
        "inside_support": inside.tolist(),
        "nearest": (np.argmin(distances, axis=1) + 1).tolist(),
        "distance_to_nearest": rounded(distances.min(axis=1)),
        "errors_median_p90_max": rounded(np.percentile(e, [50, 90, 100])),
        "errors_over_6": int(np.sum(e > 6)),
    }
    if quick:
        return ans
    samples = []
    for i in range(len(x)):
        j = np.arange(len(x)) != i
        a = fit(x[j], y[j])
        samples.append(np.linalg.norm(basis(x[i : i + 1], 10) @ a - y[i]))
    ans.update(
        leave_one_out_median_p90_max=rounded(np.percentile(samples, [50, 90, 100])),
        residuals=rounded(e),
        model=rounded(coeff, 7),
        quadratic=rounded(basis(pts, 6) @ fit(x, y, 6)),
    )
    return ans


def patches(target):
    r = np.vstack([trial(s, target) for s in ["east", "west", "center"]])
    return r[r[:, 5].argsort()]


def run(out, controls):
    out.mkdir(parents=True, exist_ok=True)
    r = patches("pilotwide")
    spans = outside(r, FR, 4) & outside(r, WI, 4, True)
    conf = {
        "sources": SOURCES,
        "software": {
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "djpeg": subprocess.run(
                ["djpeg", "-version"], check=True, capture_output=True, text=True
            ).stderr.strip(),
        },
        "frame_corners": {
            "pilotfront": FR.astype(int).tolist(),
            "pilotwide": WI.astype(int).tolist(),
        },
        "cases": {},
        "notes": "Coordinates in original pixels from top left. A local empirical fit. No metric dimensions, physical rectification, identification or error probabilities.",
    }
    fields = [
        "set",
        "front_x",
        "front_y",
        "wide_x",
        "wide_y",
        "cosine",
        "ratio",
        "sample_step",
        "xx",
        "xy",
        "yx",
        "yy",
        "forward_residual_px",
    ]
    with (out / "Pilothouse-points.csv").open("w", newline="") as f:
        doc = csv.writer(f)
        doc.writerow(fields)
        for k, p in [("all", r), ("outside", r[spans])]:
            z = keep(p)
            a = results(z)
            conf["cases"][k] = {
                "forward": a,
                "reverse": results(z, rev=True),
                "points": pixels(z),
                "sensitivity": {
                    str(t): results(keep(p, t), quick=True)
                    for t in [0.7, 0.72, 0.75, 0.77, 0.8]
                },
            }
            for row, err in zip(z, a["residuals"]):
                doc.writerow([k, *row[:4].astype(int), *rounded(row[4:], 6), err])
            print(
                k,
                len(z),
                a["projected"],
                a["inside_support"],
                a["errors_median_p90_max"],
            )
    if controls:
        z = patches("naGear")
        conf["controls"] = {
            "naGear": {str(th): len(keep(z, th)) for th in [0.7, 0.72, 0.75, 0.77, 0.8]}
        }
        print("naGear", conf["controls"]["naGear"])
    (out / "Pilothouse.json").write_text(
        json.dumps(conf, indent=2, allow_nan=False) + chr(10)
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("Choose a new or empty directory for the two output files.")
    run(args.output, args.controls)
