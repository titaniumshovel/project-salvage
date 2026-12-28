"""Read the NOAA W00040 products locally. AI analysis awaiting human review.
Run with Python 3.9+ and netCDF4, using the original filenames below.

python3 check_sheet_j.py directory-with-the-original-files

Outputs identifiers, counts and provenance only. The BAG tracking list has a
row and column per edit. It does not store a vessel track.
"""
import argparse
import csv
import gzip
import hashlib
from pathlib import Path
from collections import Counter
import xml.etree.ElementTree as ET
from netCDF4 import Dataset

BASE = "https://data.ngdc.noaa.gov/platforms/ocean/nos/coast/W00001-W02000/W00040/"
# NOAA product manifest on 28 Dec 2026. Standard MD5 values identify the
# downloaded products for replication. Review updated products separately.
FILES = {
    "BAG/W00040_MB_5m_MLLW_1of2.bag": "68f31d946a03373c97da5086d4e89d23",
    "BAG/W00040_MB_10m_MLLW_2of2.bag": "431bd38eb8bb2716aecb8d8b4442e940",
    "GEODAS/W00040.xyz.gz": "b9df8825382316ed8dc63b8544b548c0",
}


def check_bag(path, resolution):
    with Dataset(path, "r") as d:
        assert set(d.groups) == {"BAG_root"}
        g = d.groups["BAG_root"]
        assert set(g.variables) == {"elevation", "uncertainty", "tracking_list", "metadata"}
        v = g.variables
        edits = v["tracking_list"]
        assert edits.dtype.names == ("row", "col", "depth", "uncertainty", "track_code", "list_series")
        assert len(edits) == {5: 1, 10: 12}[resolution]
        metadata = ET.fromstring(v["metadata"][:].tobytes().rstrip(b"\0"))
        sources = [x.text.strip() for x in metadata.iter() if x.text and "= BASE =" in x.text]
        assert len(sources) == 1
        parts = sources[0].replace("\\", "/").split("/")
        # Retain only the relevant identifiers from this public source field.
        assert "AHB_W00040J" in parts
        assert parts[-3:] == ["A397_03_W00040J", "W00040J", f"W00040_AHB_{resolution}M.hns"]
        dates = [v.text[:10] for x in metadata.findall(".//{*}processStep")
                 for v in x.findall(".//{*}dateTime/{*}DateTime") if v.text]
        assert set(dates) == {5: {"2022-12-15"}, 10: {"2006-05-17"}}[resolution]
        print(path.name, "base source", parts[-3], parts[-1],
              "processing date(s)", sorted(set(dates)), "tracked edits", len(edits))


def check_points(path):
    with gzip.open(path, "rt") as f:
        rows = csv.DictReader(f)
        assert rows.fieldnames == ["survey_id", "lat", "long", "depth", "quality_code", "active"]
        counts = Counter((x["survey_id"], x["quality_code"], x["active"]) for x in rows)
        assert counts == {("W00040", "1", "1"): 32665, ("W00040", "18", "1"): 611}
        print(path.name, sum(counts.values()), "rows. Columns", ", ".join(rows.fieldnames))


def main(folder):
    for key, digest in FILES.items():
        p = folder / Path(key).name
        if not p.is_file():
            raise FileNotFoundError("Save the original file from " + BASE + key)
        if hashlib.md5(p.read_bytes(), usedforsecurity=False).hexdigest() != digest:
            raise ValueError("Source has changed: " + p.name)
        if key.startswith("BAG/"):
            check_bag(p, 5 if "_5m_" in key else 10)
        else:
            check_points(p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O so that checks run.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    main(parser.parse_args().folder)
