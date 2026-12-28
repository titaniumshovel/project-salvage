"""Recount NOAA's 2006 ship files offline with standard Python 3.9 or later.

Save the five files linked under "Two survey ships in 2006" in notes/sonar.md
together and run python3 check_cruise_logs.py FOLDER. No network requests.
Optional --distance uses your own local reference point. No point is built
in or written out. The measurements are to ships, never sonar targets.
"""
import argparse
import csv
from datetime import datetime
from functools import reduce
from getpass import getpass
from hashlib import sha256
from itertools import groupby
from math import cos, hypot, isfinite, radians, sin, sqrt
from operator import xor
from pathlib import Path

FINGERPRINTS = {
    "NODC_NAV1_001.ELG": "8f541c842b5b1d512b4b558f0409439ad8286d74868e0e1b3757ab476465673d",
    "NODC_NAV2_001.ELG": "38b126da2ba6af3722b04da8d1db5c93c817503b671e74ea1306b474cea2efdf",
    "NODC_NAV1_003.ELG": "91172a0af88c3a83eb2b512effa263b7b73a6b773331469629db118f00147116",
    "NODC_NAV2_003.ELG": "4957f41888cceac643877e597d64fda0544ef4a4aae5abdda5471ee71e9d498d",
    "NODC-OBS_003.ELG": "fc2feb4f22a7d21ad2ddd89ddfacd890d35057577407a63cf9bf6f0b01608cc4",
}


def records(folder, name):
    f = folder / name
    if sha256(f.read_bytes()).hexdigest() != FINGERPRINTS[name]:
        raise ValueError(f"{name} differs from the source used for the study.")
    with f.open(newline="", encoding="ascii") as stream:
        reader = csv.reader(stream)
        next(reader)
        return list(reader)


def degrees(value):
    deg, minutes = divmod(float(value[:-1]), 100)
    if minutes >= 60 or value[-1] not in "NSWE":
        raise ValueError("Invalid navigation field.")
    return (deg + minutes / 60) * (-1 if value[-1] in "WS" else 1)


def position(row, field):
    if field is None:  # Trimble receiver, separately parsed fields
        lat, lon, quality = row[3:6]
    else:  # Navigation sentence embedded in the data row
        lat, ns, lon, ew, quality = row[field + 2:field + 7]
        lat, lon = lat + ns, lon + ew
    if quality not in ("1", "2", "3") or len(lat) < 2 or len(lon) < 2:
        return None
    return degrees(lat), degrees(lon)


def valid_message(row):
    msg, _, checksum = ",".join(row[2:]).rstrip(",").partition("*")
    return (msg.startswith("$GPGGA,") and len(checksum) == 2 and
            reduce(xor, msg[1:].encode(), 0) == int(checksum, 16))


def xyz(point):
    # Earth-centered coordinates on GRS80 at zero ellipsoid height.
    phi, lam = map(radians, point)
    a, f = 6_378_137.0, 1 / 298.257222101
    e2 = f * (2 - f)
    n = a / sqrt(1 - e2 * sin(phi) ** 2)
    return (n * cos(phi) * cos(lam), n * cos(phi) * sin(lam), n * (1 - e2) * sin(phi))


def near(point, fixed):
    return point is not None and hypot(*(x - y for x, y in zip(xyz(point), fixed))) <= 100


def recount(folder, reference=None):
    tracks = []
    for cruise, key, idx in [("March", "001", [4, None]), ("June", "003", [2, 2])]:
        pair = []
        for j, field in enumerate(idx, 1):
            rows = records(folder, f"NODC_NAV{j}_{key}.ELG")
            if cruise == "June" and not all(map(valid_message, rows)):
                raise ValueError("GPS sentence check failed.")
            path = [position(r, field) for r in rows]
            print(cruise, f"receiver {j}", len(rows), "rows,", len(path) - path.count(None), "valid positions")
            pair.append((rows, path))
        tracks.append(pair)

    depths = records(folder, "NODC-OBS_003.ELG")
    ((first, aa), (second, bb)) = tracks[1]
    times = [datetime.strptime(" ".join(r[:2]), "%m/%d/%Y %H:%M:%S") for r in depths]
    if not (len(first) == len(second) == len(depths) and
            all(a[:2] == b[:2] == d[:2] for a, b, d in zip(first, second, depths)) and
            all((b - a).total_seconds() == 30 for a, b in zip(times, times[1:]))):
        raise ValueError("Misaligned or discontinuous time series.")
    print("June paired records at 30-second intervals", len(times))
    print("June nonempty depth readings", sum(bool(r[4].strip()) for r in depths))
    if reference is None:
        return
    fixed = xyz(reference)
    for (name, pair) in zip(("March", "June"), tracks):
        print(name, "fixes within 100 m per receiver", [sum(near(p, fixed) for p in path) for _, path in pair])
    inside = (near(a, fixed) and near(b, fixed) for a, b in zip(aa, bb))
    longest = max((sum(1 for _ in g) for hit, g in groupby(inside) if hit), default=0)
    print("June longest paired run in 100 m", longest, "samples,", max(0, longest - 1) / 2, "minutes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--distance", action="store_true", help="Compare your own point in this terminal")
    args = parser.parse_args()
    ref = None
    if args.distance:
        try:
            lat, lon = map(float, getpass("Local point in decimal degrees (latitude longitude): ").split())
        except ValueError:
            raise SystemExit("Enter two decimal numbers.") from None
        if not (isfinite(lat) and isfinite(lon) and abs(lat) <= 90 and abs(lon) <= 180):
            raise SystemExit("Invalid geographic range.")
        ref = lat, lon
    recount(args.folder, ref)
