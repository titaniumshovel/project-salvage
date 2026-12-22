"""Reproduce the window-patch test on a local copy of the 2009 edit.

Run python analysis/dive_video.py film.mp4 [--cuts]. Requires NumPy, SciPy,
FFmpeg and ffprobe. Does not fetch or save footage. See notes/film.md.
"""

import argparse
import hashlib
import json
import subprocess
from functools import lru_cache
from itertools import product
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi
from scipy import optimize as opt

REFERENCE = 2352
SEEDS = {
    1944: (559, 365, 0.34, 0, 0, 0.30),
    1668: (1515, 418, 0.19, 0.10, 0.02, 0.43),
}
NEARBY = {
    1944: [(1956, 602, 362), (1968, 645, 345)],
    1668: [(1656, 1568, 381), (1680, 1495, 401)],
}
FRAME_IDS = sorted(
    [REFERENCE, *SEEDS, *(n for group in NEARBY.values() for n, _, _ in group)]
)
EXPECTED = "6c8ba8e38bac44fed6e90f1829013263bc38ca7c668c554181f2ad9d7b178740"


def decode(path, filters, frames, shape):
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-loglevel",
            "error",
            "-i",
            str(path),
            "-an",
            "-vf",
            filters,
            "-fps_mode",
            "passthrough",
            "-frames:v",
            str(frames),
            "-f",
            "rawvideo",
            "pipe:1",
        ]
    )
    return np.frombuffer(raw, dtype=np.uint8).reshape((frames, *shape))


def load_frames(path):
    spec = subprocess.check_output(
        [
            "ffprobe",
            "-loglevel",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height,avg_frame_rate,nb_frames,start_time",
            "-of",
            "json",
            str(path),
        ]
    )
    info = json.loads(spec)["streams"][0]
    if (
        (info["width"], info["height"], info["avg_frame_rate"])
        != (1920, 1080, "24000/1001")
        or info.get("nb_frames") != "4452"
        or float(info.get("start_time", -1)) != 0
    ):
        raise ValueError(
            "Different size, frame rate, start or edit. Check the timings manually."
        )
    filt = "select='" + "+".join(f"eq(n,{i})" for i in FRAME_IDS) + "',format=gray"
    subset = decode(path, filt, 7, (1080, 1920))
    digest = hashlib.sha256(subset).hexdigest()
    print("Decoded sample SHA-256", digest)
    if digest != EXPECTED:
        print(
            "WARNING: decoded pixels differ. Inspect the frames before using the scores."
        )
    return dict(zip(FRAME_IDS, subset))


def xy(lo, hi, step):
    t = np.arange(-hi, hi + 1, step)
    x, y = np.meshgrid(t, t)
    use = (x * x + y * y >= lo**2) & (x * x + y * y <= hi**2)
    return x[use], y[use]


def sample(img, x, y):
    return ndi.map_coordinates(img, [y, x], order=1, mode="nearest")


def norm(a):
    v = a - a.mean()
    return v / max(1e-6, np.sqrt((v * v).sum()))


def transform(z, x, y):
    a, b, c, d, e, f = z
    return a + x * c + y * d, b + x * e + y * f


class Surface:
    def __init__(self, frames):
        self.frames = frames
        self.smooth = {
            n: ndi.gaussian_filter(v.astype(float), 4.0 if n == REFERENCE else 1.25)
            for n, v in frames.items()
        }

    def fit(self, n, seed, lo=80, hide=False):
        # Never optimize the transform on the central disk in the reference.
        image = self.smooth[n]
        a, b = seed[:2]
        if hide:
            raw = self.frames[n].astype(float)
            yy, xx = np.ogrid[:1080, :1920]
            raw[(xx - a) ** 2 + (yy - b) ** 2 <= 24**2] = 128
            image = ndi.gaussian_filter(raw, 1.25)
        x, y = xy(lo, 175, 4)
        ring = norm(self.smooth[REFERENCE][375 + y, 595 + x])
        scale = np.array([1, 1, 130, 130, 130, 130.0])
        bounds = [
            (v - w, v + w) for v, w in zip(scale * seed, [24, 24, 21, 21, 21, 21])
        ]

        def loss(v):
            aligned = norm(sample(image, *transform(v / scale, x, y)))
            return 1 - (aligned @ ring)

        trial = opt.minimize(
            loss,
            scale * seed,
            bounds=bounds,
            method="L-BFGS-B",
            options={"maxiter": 100, "ftol": 1e-10},
        )
        z = trial.x / scale
        if hide:
            # All interpolated samples must be inside the mask applied before smoothing.
            dx, dy = xy(0, 40, 2)
            tx, ty = transform(z, dx, dy)
            if not np.all(np.hypot(tx - a, ty - b) < 22.5):
                raise ValueError(
                    "The intended disk is not entirely hidden on this copy"
                )
            ref = self.frames[REFERENCE][375 + dy, 595 + dx].astype(float)
            data = sample(self.frames[n].astype(float), tx, ty)
        else:
            dx, dy = xy(0, 50, 3)
            ref = self.smooth[REFERENCE][375 + dy, 595 + dx]
            data = sample(image, *transform(z, dx, dy))
        return float(1 - trial.fun), float(norm(data) @ norm(ref))

    def report(self):
        for n, seed in SEEDS.items():
            print(n, "ring and center correlations")
            for lo in (70, 80, 90, 100):
                print("inner radius", lo, np.round(self.fit(n, seed, lo), 4))
            print("target center hidden", np.round(self.fit(n, seed, hide=True), 4))
            for number, x, y in NEARBY[n]:
                print(
                    "nearby", number, np.round(self.fit(number, (x, y, *seed[2:])), 4)
                )
            shifts = [
                self.fit(n, (seed[0] + x, seed[1] + y, *seed[2:]))
                for x, y in product((-8, 0, 8), repeat=2)
            ]
            print(
                "9 starts, min and max",
                np.round([np.min(shifts, 0), np.max(shifts, 0)], 4),
            )
            other = [
                self.fit(n, (x, y, *seed[2:]))
                for y, x in product(range(126, 956, 130), range(137, 1785, 150))
                if np.hypot(x - seed[0], y - seed[1]) >= 140
            ]
            print(
                len(other),
                "grid points, maxima by column",
                np.round(np.max(other, 0), 4),
                flush=True,
            )


def cuts(path):
    # Screen for transitions, then check the short list in the original film.
    from compare import describe, mutual, pts

    frames = decode(
        path,
        "select='not(mod(n,12))',scale=576:324:flags=area,format=gray",
        371,
        (324, 576),
    )

    @lru_cache(maxsize=6)
    def descriptors(i):
        im = frames[i].astype("f")
        z = ndi.gaussian_filter(im, 1.2)
        q = ndi.gaussian_filter(z, 8)
        contrast = np.sqrt(ndi.gaussian_filter((z - q) ** 2, 8) + 9)
        p = pts((z - q) * 25 / contrast, (12, 12, 563, 311), 1.32, 380)
        return p, describe(im, p, 1.6, np.eye(2, dtype="f"))

    def matches(i):
        p, d = descriptors(i)
        q, e = descriptors(i + 2)
        m = mutual(d, e, p, q)
        if not len(m):
            return 0
        out = []
        for row in m[m[:, 5].argsort()]:
            if row[5] >= 0.75:
                break
            if out:
                dif = np.array(out)[:, :4].reshape(-1, 2, 2) - row[:4].reshape(1, 2, 2)
                if np.min(np.sum(dif**2, axis=-1)) < 100:
                    continue
            out.append(row)
        if not out:
            return 0
        b = np.array(out)
        motion = b[:, 2:4] - b[:, :2]
        return int(
            np.sum(np.linalg.norm(motion - np.median(motion, axis=0), axis=1) <= 15)
        )

    groups = []
    for i in range(368):
        if matches(i) > 2:
            continue
        if groups and i == groups[-1][-1] + 1:
            groups[-1].append(i)
        else:
            groups.append([i])
    print("Weak intervals in units of 12 frames", len(groups), groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--cuts", action="store_true", help="also screen for edits")
    args = parser.parse_args()
    path = args.file.resolve(strict=True)
    if not path.is_file():
        raise ValueError("Expected a local movie file")
    Surface(load_frames(path)).report()
    if args.cuts:
        cuts(path)
