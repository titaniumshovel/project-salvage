"""Compare UConn's Aquanaut operations table with the later public dive index.
AI analysis awaiting human review. This offline check prints no positions.
Run with Python 3.9+ and the original KMZ. Supplying HTML captures is optional.
An archived web page can include new replay markup. Compare the table cells.

python3 check_aquanaut.py NURTEC.kmz
python3 check_aquanaut.py NURTEC.kmz Summary0401.html Later0401.html Zajac.html SHRMP.html
"""
from collections import Counter
from datetime import datetime
from decimal import Decimal
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from zipfile import ZipFile
import argparse
import xml.etree.ElementTree as ET
import re

KMZ = "https://lismap.uconn.edu/wp-content/uploads/sites/2333/2019/02/NURTEC-UConn-Total-Dives-1985-2018.kmz"
DIGEST = "a516f2f17755868ddd4ffecf5ea90d41504ef0ddae498769260b6ed85693a221"
CAPTURES = (
    "https://web.archive.org/web/20050317024510/http://www.nurc.uconn.edu/research/mis/summary.asp?Project_No=NAGL-04-01",
    "https://web.archive.org/web/20060901215758/http://www.nurc.uconn.edu/research/mis/summary.asp?Project_No=NAGL-04-01",
    "https://web.archive.org/web/20060901214238/http://www.nurc.uconn.edu/research/mis/summary.asp?Project_No=NAGL-05-04A",
    "https://web.archive.org/web/20060512013337/http://www.nurc.uconn.edu/research/mis/summary.asp?Project_No=NAGL-01-09D",
)
# Transcriptions from Operations (leg 2 for NAGL-01-09D, leg 1 otherwise). The table only says 'Depth (m)'.
# Each tuple gives leg start and end, dive count, dive hours and depth.
TABLE = {
    "NAGL-01-09D": ("7/23/2004", "7/24/2004", 4, "7.39", "128.02"),
    "NAGL-04-01": ("7/16/2004", "7/22/2004", 16, "22.1037", "142.34"),
    "NAGL-05-04A": ("6/28/2005", "7/6/2005", 5, "31.28", "73.17"),
}
SYSTEM = "Hela ROV (modified Phantom III S2+2)"
FIELDS = {"Project_No_", "Dive_No_", "System_Dive_No_", "Date", "Dive_Time__hr_",
          "Dive_System", "Vessel", "Depth__m_", "Total_Dives"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, text):
        self.parts.append(text)


def check_capture(path, project):
    reader = Text()
    reader.feed(path.read_text(encoding="latin1"))
    reader.close()
    text = " ".join(" ".join(reader.parts).split())
    start, end, count, hours, depth = TABLE[project]
    assert "Project Number: " + project + " " in text
    leg = "Leg 2" if project == "NAGL-01-09D" else "Operations: Leg 1"
    expected = (f"{leg} Begin Date: {start} End Date: {end} "
                "Support Vessel/Platform: R/V Connecticut System Dives "
                f"Dive Time (hrs) Depth (m) {SYSTEM} {count} {hours} {depth}")
    assert expected in text, f"Review the Operations table in {path.name}"
    print("Confirmed table cells", path.name, project)


def rows(path):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("New file version. Check changes before comparing.")
    with ZipFile(path) as z:
        doc = z.read("doc.kml")
    for p in ET.fromstring(doc).findall(".//{*}Placemark"):
        yield {r.get("name"): (r.text or "").strip()
               for r in p.findall(".//{*}SimpleData") if r.get("name") in FIELDS}


def date(s):
    return datetime.strptime(s, "%m/%d/%Y").date()


def check(path):
    items = list(rows(path))
    assert len(items) == 3935
    for project, (start, end, count, hours, depth) in TABLE.items():
        data = [r for r in items if r["Project_No_"] == project]
        normalized = lambda s: re.sub(r"[^A-Z0-9]", "", s.upper())
        assert [r for r in items if normalized(r["Project_No_"]) == normalized(project)] == data
        assert all(r["Dive_System"] == SYSTEM and r["Vessel"] == "R/V Connecticut"
                   and r["Total_Dives"] == "1" for r in data)
        days = [date(r["Date"]) for r in data]
        assert date(start) <= min(days) <= max(days) <= date(end)
        numbers = sorted(int(r["System_Dive_No_"]) for r in data)
        sequence = sorted(int(r["Dive_No_"]) for r in data)
        assert sequence == list(range(1, len(data) + 1))
        total = sum(Decimal(r["Dive_Time__hr_"]) for r in data)
        deepest = max(Decimal(r["Depth__m_"]) for r in data)
        diff = count - len(data), Decimal(hours) - total
        print(project, "map dates", min(days), max(days), "project dives", sequence,
              "vehicle numbers", numbers)
        print("Reported:", count, hours, depth, "Map count, hours, max depth:",
              len(data), total, deepest, "Differences (dives, hours):", *diff)
        if project == "NAGL-04-01":
            assert numbers == list(range(23, 35))
            assert diff == (4, Decimal("11.1370")) and deepest == Decimal("103.94")
            assert Counter(d.day for d in days) == {17: 4, 18: 2, 19: 4, 20: 2}
        else:
            first = 39 if project == "NAGL-01-09D" else 84
            assert numbers == list(range(first, first + count))
            assert diff == (0, 0) and deepest == Decimal(depth)
    july = Counter(r["Project_No_"] for r in items if "hela" in r["Dive_System"].lower()
                   and re.fullmatch(r"0?7[/-]\d+[/-](?:20)?04", r["Date"]))
    assert july == {"NAGL-04-01": 12, "NAGL-01-09D": 4}
    print("July 2004 mapped Hela rows by project", dict(july))
    print("The difference is dive time. It does not measure recording time or allocate tape numbers.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kmz", type=Path)
    parser.add_argument("captures", nargs="*", type=Path)
    args = parser.parse_args()
    if args.captures:
        if len(args.captures) != len(CAPTURES):
            parser.error("Supply the four archived pages in CAPTURES order, or none.")
        for path, url in zip(args.captures, CAPTURES):
            check_capture(path, url.split("=")[-1])
    else:
        print("Using the transcribed tables. Supply HTML captures to check the source cells.")
    check(args.kmz)
