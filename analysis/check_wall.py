"""Recount the two-size checks and their sensitivity. No downloads or image processing.

Run this script with Python 3.10+ from any directory. This checks the published
measurements, not the visual interpretation or the identity of the boat.
"""
import csv
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent
SIZES = ("small", "large")


def rows(filename):
    with (DATA / filename).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def key(row):
    return row["first"], int(row["second"])


def test_grid(filename):
    values = rows(filename)
    assert len(values) == len({key(r) for r in values})
    for row in values:
        assert abs(float(row["seconds"]) - int(row["second"]) * 1001 / 24000) < 0.000051
        assert (row["both"] == "yes") == all(row[k + "_clear"] == "yes" for k in SIZES)
        for size in SIZES:
            if row[size + "_clear"] == "yes":
                assert int(row[size + "_inliers"]) >= 7
                assert float(row[size + "_areaA"]) >= 0.25
                assert float(row[size + "_areaB"]) >= 1
            signal = row[size + "_correlation"]
            shifted = row[size + "_largest_shifted"]
            if signal and signal != shifted:
                assert (float(signal) > float(shifted)) == (row[size + "_above_shifts"] == "True")
    return {key(r): r for r in values}


def main():
    wall = test_grid("wall-tests.csv")
    follow = test_grid("shot-tests.csv")
    assert len(wall) == 779 and len(follow) == 407
    for n in (0, 840, 1632, 1968, 2350, 3504, 4168):
        assert all((f"K{k:02d}", n) in wall for k in range(1, 86))
    both = {k: r for k, r in wall.items() if r["both"] == "yes"}
    assert len(both) == 24
    assert all(r[s + "_above_shifts"] == "True" for r in both.values() for s in SIZES)
    for threshold in (7, 10, 12, 15):
        accepted = defaultdict(set)
        for (k, frame), row in both.items():
            if min(int(row[s + "_inliers"]) for s in SIZES) >= threshold:
                accepted[k].add(frame)
        common = sorted(accepted["K01"] & accepted["K14"])
        print(f"At least {threshold} points in each view. Common frames {common}")
    # Shot test 2150 shows why agreement on the geometry alone can be misleading.
    assert follow["K01", 2150]["both"] == "yes"
    assert all(follow["K01", 2150][s + "_above_shifts"] == "False" for s in SIZES)
    # The coordinates are supplied in percent of each image from its top left.
    counts = defaultdict(set)
    for pt in rows("wall-points.csv"):
        for col in ("x_photo", "y_photo", "x_film", "y_film"):
            assert 0 <= float(pt[col]) <= 100
        counts[pt["photo"], int(pt["frame"]), pt["size"]].add(int(pt["id"]))
    assert len(counts) == 16
    for (photo, frame, size), ids in counts.items():
        grid = wall if frame != 72 else follow
        n = int(grid[photo, frame][size + "_inliers"])
        assert ids == set(range(1, n + 1))
    guide = rows("guide-photo.csv")
    for view in ("copy", "original"):
        passed = {int(r["second"]) for r in guide if r["size"] == view
                  and r["clear"] == "yes" and r["above_shifts"] == "True"}
        assert set(range(1938, 2017, 6)) <= passed
    print("Verified all 16 point sets and 14 timestamps for the guide photo.")
    print("These are related frames from one camera pass. AI analysis needs human review.")


if __name__ == "__main__":
    main()
