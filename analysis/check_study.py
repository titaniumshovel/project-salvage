"""Check the publisher's unmodified MEPS 685, 19–29 supplement locally, without printing locations.
AI analysis only. Retrieve the spreadsheet from https://doi.org/10.3354/meps13987.
Run python3 analysis/check_study.py PATH_TO_XLSX. Only the cited edition is accepted.
"""
import hashlib
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

DIGEST = "f5432aa677b86384287aba3ed8b0bcace025e7960161960e9da522014cafa4b6"


def check(filename):
    if hashlib.sha256(filename.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Different file. Check the edition against the publisher before comparing.")
    with ZipFile(filename) as source:
        def read(name):
            return ET.fromstring(source.read("xl/" + name + ".xml"))

        sheets = [node.get("name") for node in read("workbook").iterfind(".//{*}sheet")]
        assert sheets[1] == "Totals"
        strings = ["".join(node.itertext()) for node in read("sharedStrings")]

        def column_data(n, letters):
            cells = {}
            for node in read("worksheets/sheet" + str(n)).iterfind(".//{*}c"):
                cell = node.get("r")
                if cell[0] not in letters or not cell[1:].isdigit():
                    continue
                value = node.findtext("{*}v")
                if value:
                    cells[cell] = strings[int(value)] if node.get("t") == "s" else value
            return cells

        assert "10.3354/meps13987" in column_data(1, "A")["A3"]
        data = column_data(2, "ABEGH")
    assert [data[k + "1"] for k in "ABEGH"] == [
        "Year sampled", "Shipwreck", "Depth (m)", "Age (years)", "Material"]
    indices = sorted(int(k[1:]) for k in data if k.startswith("B") and k != "B1")
    assert indices == list(range(2, 20))
    assert len({data["B" + str(i)] for i in indices}) == 18
    assert all(int(data["G" + str(i)]) > 0 for i in indices)
    dated = [i for i in indices if data["A" + str(i)] == "2009"]
    metal = [i for i in indices if data["H" + str(i)] == "Metal"]
    assert dated == [16, 17, 18] and metal == [10, 11, 15]
    assert all(data["H" + str(i)] == "Wood" for i in dated)
    labels = {data["B" + str(i)]: data["A" + str(i)] for i in indices
              if data["B" + str(i)].startswith("STB-")}
    assert len(labels) == 10
    assert {k for k, v in labels.items() if v == "2009"} == {"STB-024", "STB-025", "STB-027"}
    assert labels["STB-016"] == "2004" and labels["STB-005"] == "2012"
    print("STB labels", len(labels), "of", len(indices))
    print("STB-016 sampled in", labels["STB-016"], "and STB-005 in", labels["STB-005"])
    print("Rows with 2009 samples", dated)
    print("Depths in meters", [int(data["E" + str(i)]) for i in dated])
    print("Rows labeled metal", metal)
    print("Names in those rows", [data["B" + str(i)] for i in metal])
    print("This tests the published sample only. The archive inventory remains unknown.")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("Run python3 analysis/check_study.py PATH_TO_XLSX without -O")
    check(Path(sys.argv[1]))
