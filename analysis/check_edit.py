"""Check the sequence of shots in three NOAA recordings.

Run with Python 3.9+, NumPy and FFmpeg with HTTPS support. This uses the
network. FFmpeg seeks into three public NOAA MP4 files. Only six seconds
of each are decoded here and no video files are written. Data transfer can
be larger if the server or the local FFmpeg build does not support seeking.

The event labels and approximate search windows come from the archive
and visual review. All cut positions are found separately per recording.
This compares editorial reuse. It cannot identify a vessel or a dive.
"""
from itertools import combinations
import subprocess

import numpy as np


BASE = "https://sanctuaries.noaa.gov/media/videos/"
SOURCES = (
    ("17 Sep 2019", "20190917-stellwagen-bank-facebook-live", 188),
    ("19 Sep 2019", "20190919-stellwagen-live", 148),
    ("Aug 2020", "20200813-sbnms-promo", 5),
)
FPS, WIDTH, HEIGHT, SECONDS = 30, 192, 108, 6


def read_center(stem, start):
    cmd = [
        "ffmpeg", "-nostdin", "-v", "error", "-rw_timeout", "20000000",
        "-ss", str(start), "-i", BASE + stem + ".mp4", "-t", str(SECONDS),
        "-an", "-vf", f"fps={FPS},scale={WIDTH}:{HEIGHT}:flags=area,format=gray",
        "-pix_fmt", "gray", "-f", "rawvideo", "pipe:1",
    ]
    data = subprocess.run(cmd, stdout=subprocess.PIPE, check=True, timeout=120).stdout
    frames = np.frombuffer(data, dtype=np.uint8).reshape(-1, HEIGHT, WIDTH)
    if len(frames) != FPS * SECONDS:
        raise ValueError(f"{stem} returned {len(frames)} samples. Check the URL and decoder.")
    # Exclude the margins, then center each view and give it unit length.
    pixels = frames[:, 12:96, 20:172].reshape(len(frames), -1).astype(float)
    pixels -= pixels.mean(axis=1, keepdims=True)
    norms = np.linalg.norm(pixels, axis=1, keepdims=True)
    if np.any(norms == 0):
        raise ValueError("A constant image has no defined Pearson correlation.")
    return pixels / norms


def corr(a, b):
    """One Pearson correlation per aligned pair of normalized frames."""
    if a.shape != b.shape:
        raise ValueError("Sample counts differ. Inspect the cuts before comparing.")
    return (a * b).sum(axis=1)


def shots(pixels, threshold=0.70):
    cuts = np.flatnonzero(corr(pixels[1:], pixels[:-1]) < threshold) + 1
    if len(cuts) != 3:
        raise ValueError(f"Expected three scene changes. Review the detected samples {cuts}.")
    a, b, c = cuts
    if a < 10 or b - a < 20 or c - b < 20:
        raise ValueError("Detected clips are too short for the checks.")
    return cuts, (pixels[a-10:a], pixels[a:b], pixels[b:c])


def main():
    runs = {}
    for label, stem, start in SOURCES:
        pixels = read_center(stem, start)
        cuts, intervals = shots(pixels)
        for threshold in (0.50, 0.85):
            alternate, _ = shots(pixels, threshold)
            if not np.array_equal(cuts, alternate):
                raise ValueError("Cut boundaries depend on the threshold.")
        print(label, "cuts (seconds)", *(f"{start + k/FPS:.3f}" for k in cuts))
        runs[label] = intervals
    for a, b in combinations(runs, 2):
        print(a, "vs", b)
        for name, x, y in zip(("preceding", "wreck", "following"), runs[a], runs[b]):
            r = corr(x, y)
            print(f"  {name:10} n={len(r):2} mean={r.mean():.4f} min={r.min():.4f}")
            if name == "wreck":
                # Same moving subject, misaligned by 0.3 seconds in either direction.
                mid = x[9:-9]
                means = [corr(mid, other).mean() for other in (y[:-18], y[9:-9], y[18:])]
                print("  middle, shifts -9 / 0 / +9", *(f"{v:.4f}" for v in means))


if __name__ == "__main__":
    main()
