#!/usr/bin/env python3
"""Reproduce the public hull comparison offline, using only Python 3's standard library."""
import argparse
import csv
import json
from pathlib import Path
import sys

OBS = Path(__file__).resolve().parent.parent / "hulls" / "observations.js"
WEIGHTS = {"base": (40, 35, 25), "length": (25, 50, 25), "rig": (55, 25, 20)}
LAYOUT = {"stern": 1.0, "trawl": .65, "side": .35, "other": .15, "missing": None}


def read_observations():
    # Plain JSON assigned to a constant so the same dataset works over file://.
    text = OBS.read_text(encoding="utf-8").strip()
    prefix = "const HULL_DATA = "
    if not text.startswith(prefix) or not text.endswith(";"):
        raise ValueError("Unexpected observations format")
    return json.loads(text[len(prefix):-1])


def support(row, center=65, weights="base", allowance=12):
    layout, length, registered, beam = row[:4]
    size = width = None
    if length is not None:
        extra = allowance if registered else 0
        distance = max(0, length-center, center-(length+extra))
        size = min(.8 if registered else 1, max(0, (18-distance)/15))
    if beam is not None:
        width = max(0, min(1, (beam-14)/4, (32-beam)/10))
    parts = list(zip((LAYOUT[layout], size, width), WEIGHTS[weights]))
    low = sum(x*w for x, w in parts if x is not None)
    missing = sum(w for x, w in parts if x is None)
    return round(low, 3), round(low+missing, 3), 100-missing


def scenarios():
    for center in (55, 65):
        for w in WEIGHTS:
            for allowance in (12, 0):
                yield center, w, allowance


def verify(data):
    count, rows = data["cohort"], data["sample"]
    assert count == 475 and len(rows) == count + 3
    assert len(data["examples"]) == 26
    examples = {v["row"]: v for v in data["examples"]}
    assert len(examples) == 26 and set(range(count, len(rows))) <= examples.keys()
    assert sum(v[0] == "missing" for v in rows[:count]) == 234
    assert sum(v[3] is None for v in rows[:count]) == 1
    for row in rows:
        assert len(row) == 6 and type(row[2]) is bool
        assert row[1] > 0 and (row[3] is None or row[3] > 0)
        assert [support(row, c)[0] for c in (55, 65)] == row[4:]
        for args in scenarios():
            low, high, coverage = support(row, *args)
            assert 0 <= low <= high <= 100
            assert abs(high-low+coverage-100) < 1e-6
    strong = {j for j, r in enumerate(rows[:count]) if max(r[4:]) == 100}
    assert len(strong) == 16 and strong <= examples.keys()
    assert sum(examples[j]["group"] == "elsewhere" for j in strong) == 5
    assert sum(examples[j]["group"] == "uncertain" for j in strong) == 1
    later = [examples[j]["boarding"] for j in strong if examples[j]["group"] == "later"]
    assert len(later) == 10 and all(x["day"] >= "2009-09-01" for x in later)
    assert support(["missing", None, True, None]) == (0, 100, 0)
    assert support(["stern", 65, False, 19]) == (100, 100, 100)
    assert support(["stern", 70, False, None]) == (70.333, 95.333, 75)
    assert support(["stern", 52, True, 19]) == (93, 93, 100)
    assert support(["stern", 52, True, 19], allowance=0) == (76.667, 76.667, 100)


def revise(rows):
    changed = 0
    seen = set()
    with Path(__file__).with_name("lengths.csv").open(encoding="utf-8", newline="") as f:
        for item in csv.DictReader(f):
            i = int(item["row"]) - 1
            assert 0 <= i < 475 and i not in seen
            seen.add(i)
            r = rows[i]
            assert r[1] == float(item["original_ft"]) and r[2] == (item["old_basis"] == "registered")
            assert r[4:] == [float(item["before_55"]), float(item["before_65"])]
            assert item["boarding"] >= "2009-09-01" and item["activity"].isdigit()
            r[1:3] = [float(item["overall_ft"]), False]
            new = [support(r, center)[0] for center in (55, 65)]
            assert new == [float(item["after_55"]), float(item["after_65"])]
            changed += r[4:] != new
            assert max(new) < 100 and max(r[4:]) < 100
            r[4:] = new
    assert len(seen) == 11 and changed == 9


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="Print every row and scenario as CSV")
    parser.add_argument("--recheck", action="store_true", help="Substitute 11 additional overall measurements")
    args = parser.parse_args()
    data = read_observations()
    verify(data)
    rows, count = data["sample"], data["cohort"]
    if args.recheck:
        revise(rows)
        verify(data)
    if args.csv:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(("row", "in_cohort", "center_ft", "weights", "allowance_ft",
                         "points", "upper_if_missing_fits", "observed_weight"))
        for i, r in enumerate(rows):
            for case in scenarios():
                writer.writerow((i+1, int(i < count), *case, *support(r, *case)))
    else:
        print("Updated lengths" if args.recheck else "First comparison")
        print(f"Verified {len(rows)} records × 12 scenarios. Totals exclude the 3 extra examples.")
        for c in (55, 65):
            estimates = [support(r, c) for r in rows[:count]]
            n = sum(low == 100 for low, _, _ in estimates)
            m = sum(low < 100 and high == 100 for low, high, _ in estimates)
            high = sum(low >= 90 for low, _, _ in estimates)
            print(f"{c} ft   {high} at least 90   {n} full fits   {m} additional rows could reach 100 with missing evidence")


if __name__ == "__main__":
    main()
