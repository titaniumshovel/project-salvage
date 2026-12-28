"""Read public source files offline. No dependencies beyond Python 3.9+.
Place the five 0001613 NAV1 logs, THOMASJEFFERSON_2003.zip from 0001339
and sb_photolocs.zip from USGS DS469 together in one folder.
Run python3 check_ship_logs.py FOLDER. See notes/sonar.md for sources.
The optional --distance prompt accepts a user's own point locally.
No position is embedded, printed, saved or transmitted.
"""
import argparse
from bisect import bisect_left
import csv
from datetime import datetime, timedelta
import hashlib
from math import asin, cos, radians, sin, sqrt
from pathlib import Path
import statistics
import struct
from zipfile import ZipFile


# Fingerprints of the source copies used for the published count.
EXPECTED = {
    "NODC_NAV1_001.ELG": "f32908be57302cd0013457800fd36985f18a88531139f8e683e0720beb15d5f7",
    "NODC_NAV1_002.ELG": "5cad1d7553bc6e111c50d20964e5cb8240fd941f8ecec59b9262523db228177c",
    "NODC_NAV1_003.ELG": "10130c888e56a92734104ba3571c7105cac0529a2b889b78ab4ec9e4f212ea28",
    "NODC_NAV1_004.ELG": "dc3df14d9f23c2f6b482e102359bb7fd52561199eb64aff2dd052011dd0e43b0",
    "NODC_NAV1_005.ELG": "e0919c864ef46167146c4f09bec9cb41043fe123bf760b700ad45f7eb8bc301c",
    "sb_photolocs.zip": "ecfac3728cd84266ce21912796aedff0b5ddd48b9c04364a1c8271c29c284b14",
    "THOMASJEFFERSON_2003.zip": "3615bf854f82d2440d5cc6457b0c640b35b553c79bd057a2841afc59394cf1d6",
}


def files(folder):
    for filename, fingerprint in EXPECTED.items():
        path = folder / filename
        if hashlib.sha256(path.read_bytes()).hexdigest() != fingerprint:
            raise ValueError(f"Check file version or line endings for {filename}")
    return folder


def casts(path):
    times = set()
    with ZipFile(path) as archive:
        for name in archive.namelist():
            lines = archive.read(name).decode("latin-1").splitlines()
            stamp = datetime.strptime(" ".join(lines[1].split()), "DATE %y-%m-%d TIME: %H%M Z")
            if datetime(2003, 9, 29) <= stamp < datetime(2003, 10, 5):
                if lines[0].split()[1] != "TJ" or stamp in times:
                    raise ValueError("Check cast platform or duplicate minute")
                times.add(stamp)
    return times


def navigation(path):
    with path.open(encoding="latin-1", newline="") as f:
        data = csv.reader(f)
        columns = next(data)
        if columns[2:5] != ["NORTHSTAR-TIME", "NORTHSTAR-LAT", "NORTHSTAR-LON"]:
            raise ValueError("Unexpected navigation columns")
        times, points = [], []
        previous = None
        for date, clock, gps, lat, lon, *_ in data:
            stamp = datetime.strptime(date + clock, "%m/%d/%Y%H:%M:%S")
            if previous and (stamp - previous).total_seconds() != 30:
                raise ValueError("Gap within a logging event")
            previous = stamp
            fix = datetime.combine(stamp.date(), datetime.strptime(gps, "%H%M%S").time())
            if fix > stamp + timedelta(hours=12):
                fix -= timedelta(days=1)
            if times and not 29 <= (fix - times[-1]).total_seconds() <= 31:
                raise ValueError("Check GPS clock")
            times.append(fix)
            # Western longitudes switch sign between source files.
            points.append((float(lat), -abs(float(lon))))
    return times, points


def photos(path):
    # USGS point geometry, indexed by the accompanying dBASE records.
    with ZipFile(path) as archive:
        dbf = archive.read("sb_photolocs/sb_photolocs.dbf")
        shp = archive.read("sb_photolocs/sb_photolocs.shp")
    count, offset, width = struct.unpack_from("<IHH", dbf, 4)
    if len(shp) != 100 + 28 * count or struct.unpack_from("<I", shp, 32)[0] != 1:
        raise ValueError("Expected a point file")
    fields = {}
    loc = 1
    for pos in range(32, offset - 1, 32):
        name = dbf[pos:pos + 11].rstrip(b"\0").decode("ascii")
        size = dbf[pos + 16]
        fields[name] = slice(loc, loc + size)
        loc += size
    for i in range(count):
        row = dbf[offset + i * width:offset + (i + 1) * width]
        if row[fields["WHCMSC_Fie"]].strip() != b"04010":
            continue
        if row[fields["Time_Zone"]].strip() != b"GMT":
            raise ValueError("Unexpected time zone")
        date = row[fields["Julian_Dat"]].decode().strip()
        stamp = datetime.strptime("2004:" + date, "%Y:%j:%H:%M:%S")
        lon, lat = struct.unpack_from("<dd", shp, 112 + 28 * i)
        yield stamp, (lat, lon), row[fields["Station_No"]].strip()


def distance(a, b):
    # Spherical check in meters. The field note uses an ellipsoidal calculation.
    y1, x1, y2, x2 = map(radians, a + b)
    h = sin((y2 - y1) / 2)**2 + cos(y1) * cos(y2) * sin((x2 - x1) / 2)**2
    return 2 * 6_371_008.8 * asin(sqrt(min(1, h)))


def errors(logs, records, hours=0):
    for original, point, _ in records:
        t = original + timedelta(hours=hours)
        for times, places in logs:
            if times[0] <= t <= times[-1]:
                i = max(1, bisect_left(times, t))
                f = (t - times[i - 1]) / (times[i] - times[i - 1])
                here = tuple(a + f * (b - a) for a, b in zip(places[i - 1], places[i]))
                yield distance(point, here)
                break  # Never span a gap between files.


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("folder", type=Path)
    cli.add_argument("--distance", action="store_true")
    args = cli.parse_args()
    root = files(args.folder)
    casts_seen = casts(root / "THOMASJEFFERSON_2003.zip")
    print("Distinct TJ cast minutes, Sept 29 through Oct 4:", len(casts_seen))
    logs = [navigation(root / f"NODC_NAV1_{i:03}.ELG") for i in range(1, 6)]
    print("Ship fixes by file:", [len(times) for times, _ in logs])
    print("Total, NOAA 0001613:", sum(len(times) for times, _ in logs))
    records = list(photos(root / "sb_photolocs.zip"))
    print("USGS photo records:", len(records), "stations:", len({r[2] for r in records}))
    for hours in (0, -4, 4):
        diff = list(errors(logs[1:4], records, hours))
        print(f"Shift {hours:+} h, {len(diff)} paired, median {statistics.median(diff):,.1f} m")
    if args.distance:
        from getpass import getpass
        lat, lon = map(float, getpass("Your comparison point, decimal lat lon: ").split())
        if not -90 <= lat <= 90 or not -180 <= lon <= 180:
            raise ValueError("Invalid geographic range")
        gaps = [distance((lat, lon), p) for _, points in logs for p in points]
        print(f"Nearest logged ship fix, spherical check: {min(gaps) / 1000:.2f} km")
        print("Fixes inside 5 km:", sum(x < 5000 for x in gaps))


if __name__ == "__main__":
    main()
