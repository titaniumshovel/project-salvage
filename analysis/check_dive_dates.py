"""Check the 2004 cruise window and two broadcasts against the UConn index.
AI analysis awaiting human review.

Save UConn's original KMZ from SOURCE below. Run on Python 3.9+:
  python3 check_dive_dates.py NURTEC.kmz
The map has multiple kinds of dive. Check all of them regardless of project,
vehicle or site name. Do not read out coordinates or assume consecutive IDs.
"""
import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

SOURCE = "https://lismap.uconn.edu/wp-content/uploads/sites/2333/2019/02/NURTEC-UConn-Total-Dives-1985-2018.kmz"
DIGEST = "a516f2f17755868ddd4ffecf5ea90d41504ef0ddae498769260b6ed85693a221"
TEST_DAYS = ("2004-07-21", "2004-07-22", "2005-07-10", "2006-07-15")


def parse(value):
    if value in ("", "n/a"):
        return ""
    for fmt in ("%m/%d/%Y", "%m/%d/%y", "%m-%d-%y", "%m-%d-%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            continue
    raise ValueError(f"Unexpected date format: {value}")


def check(path):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("The file has changed. Review the new version separately.")
    with ZipFile(path) as files:
        assert files.namelist() == ["doc.kml"]
        kml = files.read("doc.kml")
    dates = Counter()
    missing = Counter()
    conflicts = []
    hela = []
    for point in ET.fromstring(kml).findall(".//{*}Placemark"):
        row = {f.get("name"): (f.text or "").strip()
               for f in point.findall(".//{*}SimpleData")
               if f.get("name") in ("Year", "Date", "Dive_System", "System_Dive_No_", "Vessel")}
        year = row["Year"]
        day = parse(row["Date"])
        if "hela" in row["Dive_System"].casefold():
            hela.append((int(row["System_Dive_No_"]), day, row["Vessel"]))
        if not day:
            missing[year] += 1
            continue
        # Keep conflicting values in the date search.
        dates[day] += 1
        if year != day[:4]:
            conflicts.append((day, year))
    n = sum(dates.values()) + sum(missing.values())
    assert n == 3935 and missing == {"1997": 3, "2002": 1, "2010": 1}
    assert len(conflicts) == 36
    july = [y for d, y in conflicts if d.startswith("2005-07")]
    assert july == ["1992"] * 9
    print(n, "map entries,", sum(missing.values()), "missing dates,", len(conflicts), "year conflicts")
    for day in TEST_DAYS:
        print(day, dates[day], "matching date fields")
        assert dates[day] == 0
    assert len(hela) == 125
    july04 = sorted(t for t in hela if t[1] and t[1].startswith("2004-07"))
    assert [n for n, _, _ in july04] == list(range(23, 35)) + list(range(39, 43))
    assert all(ship == "R/V Connecticut" for _, _, ship in july04)
    assert july04[11:13] == [(34, "2004-07-20", "R/V Connecticut"),
                             (39, "2004-07-23", "R/V Connecticut")]
    assert not any(35 <= n <= 38 for n, _, _ in hela)
    assert not any(43 <= n <= 47 for n, _, _ in hela)
    print(len(hela), "Hela entries in all years,", len(july04), "in July 2004")
    print("Numbers on either side of the date gap:", july04[11:13])
    print("No Hela entries numbered 35–38 or 43–47. Allocation is unknown.")
    print("The index alone cannot rule out visits on dates missing from the map.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that all checks are active.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kmz", type=Path)
    check(parser.parse_args().kmz)
