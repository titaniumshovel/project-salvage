"""Reproduce the survey receipt check from a NARA CSV and a NOAA inventory.
AI analysis awaiting human review.

Use Python 3 with no added packages. Save the public CSV and JSON from the URLs below.
Run python3 check_survey_receipt.py HYDEXMODIFIED.CSV nos-hydro-archive.json > survey-receipts.csv
Versions checked on 27 December 2026. NCEI posts a changing inventory.
A later version can be checked using --current-inventory. It may give different results.
This reads an offline file. It does not extract soundings, positions or logs.
"""
import argparse
import csv
import json
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import sys

SOURCE = "https://catalog.archives.gov/medialz/electronic-records/rg-370/HSRF/HYDEXMODIFIED.CSV"
SHA = "d41ebad1db78819bb45cd8600cc67f94812758d1e963bc2bca839b1bd83b9808"
INVENTORY = "https://www.ngdc.noaa.gov/mgg/json/nos-hydro-archive.json"
INVENTORY_SHA = "dc317f75cdf84a428f72ac0a261481ddddda15ac813666350488e7c6bff49163"
ARCHIVE_FIELDS = ["Raw Archived", "Field Archived", "Processed Archived",
                  "Support Archived", "Products Archived", "NBS Data", "NBS Products"]
PROJECT = "OPR-A397-TJ-03"
DAY = "2005-02-03"
COLUMNS = ["Survey", "Project", "Year", "FieldUnit", "ProcessingCenter",
           "Assigned", "FldwrkBeg", "FldwrkEnd", "TidesRequest", "TidesReceived", "ReceivedPC"]


def iso(s):
    if not s:
        return ""
    return datetime.strptime(s.split()[0], "%m/%d/%Y").date().isoformat()


def read_registry(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != SHA:
        raise ValueError("File differs from the archived version. Check the source and the field definitions.")
    with path.open(encoding="latin-1", newline="") as f:
        src = csv.DictReader(f)
        rows = list(src)
        assert len(src.fieldnames) == len(set(src.fieldnames)) == 80
    assert len(rows) == 13119 and all(None not in r and None not in r.values() for r in rows)
    # The NARA manifest has 13,122 lines. The user note counts 13,119 records.
    # Two quoted multiline fields and a header explain the difference.
    assert len(raw.splitlines()) == 13122
    assert [r["Survey"] for r in rows if any("\n" in x for x in r.values())] == ["H11496", "H11076"]
    # The user note, scan 2, also lists missing values in the entire file.
    assert sum(not r["ReceivedPC"] for r in rows) == 12494
    assert sum(not r["Project"] for r in rows) == 9240
    on_day = [r for r in rows if iso(r["ReceivedPC"]) == DAY]
    assert len(on_day) == 15 and {r["Project"] for r in on_day} == {PROJECT}
    assert {r["ProcessingCenter"] for r in on_day} == {"AHB"}
    targets = {}
    for i, r in enumerate(rows, 1):
        if r["Project"] != PROJECT:
            continue
        result = {"data_record": i}
        result.update({k: iso(r[k]) if k in COLUMNS[5:] else r[k] for k in COLUMNS})
        assert result["Survey"] not in targets
        targets[result["Survey"]] = result
    assert set(targets) == {"W%05d" % n for n in range(37, 54)} | {"H11277"}
    assert targets["W00043"]["ReceivedPC"] == "2004-05-13"
    assert targets["H11277"]["ReceivedPC"] == "2004-09-03"
    assert targets["W00049"]["ReceivedPC"] == ""
    for key in ("W00040", "W00041"):
        t = targets[key]
        assert t["ReceivedPC"] == DAY and t["FieldUnit"] == "THOMAS JEFFERSON"
        assert t["TidesRequest"] == "2003-10-15" and t["TidesReceived"] == "2004-02-17"
    return list(targets.values())


def compare_archive(rows, inventory, current=False):
    raw = inventory.read_bytes()
    frozen = sha256(raw).hexdigest() == INVENTORY_SHA
    if not (frozen or current):
        raise ValueError("NCEI changed the inventory. Use --current-inventory to recalculate.")
    data = json.loads(raw)["data"]
    by_id = {r["Survey"]: r for r in data}
    assert len(by_id) == len(data)
    if frozen:
        assert len(data) == 4469
    missing = []
    undated = []
    for r in rows:
        survey = r["Survey"]
        record = by_id.get(survey)
        if not record:
            missing.append(survey)
        r["inventory_row"] = "yes" if record else "no"
        for key in ARCHIVE_FIELDS:
            val = record[key] if record else ""
            if val:
                assert datetime.strptime(val, "%Y-%m-%d").date().isoformat() == val
            r[key] = val
        if r["ReceivedPC"] == DAY and record:
            if not any(r[key] for key in ARCHIVE_FIELDS[:3]):
                undated.append(survey)
            if frozen:
                assert r["Products Archived"]
    if frozen:
        assert missing == ["W00049"]
        assert undated == ["W00040", "W00042"]
        assert sum(bool(t["Processed Archived"]) for t in rows if t["ReceivedPC"] == DAY) == 13
        assert sum(bool(t["Raw Archived"]) for t in rows if t["ReceivedPC"] == DAY) == 8
    print("Registry project IDs absent from inventory:", missing, file=sys.stderr)
    print("Receipt group with rows but no raw, field or processed date:", undated, file=sys.stderr)
    return rows


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with checks enabled, without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", type=Path)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--current-inventory", action="store_true")
    args = parser.parse_args()
    rows = compare_archive(read_registry(args.registry), args.inventory, args.current_inventory)
    writer = csv.DictWriter(sys.stdout, fieldnames=["data_record"] + COLUMNS + ["inventory_row"] + ARCHIVE_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
