"""Check full-score sensitivity on the original 475 physical observations.
AI analysis awaiting human review. Standard Python 3. No network or writes.
"""
import csv
from pathlib import Path

from hulls import read_observations, revise

rows = read_observations()["sample"][:475]
with Path(__file__).with_name("fit-inputs.csv").open(encoding="utf-8", newline="") as fp:
    records = list(csv.DictReader(fp))
inputs = {int(r["sample_index"]): r for r in records}
assert len(records) == len(inputs) == 93
assert set(inputs) == {i for i, r in enumerate(rows) if r[0] == "stern"}


def full(center, yard_cap=False, beam_top=22, drop_subtype=False,
         require_explicit=False, length_window=3):
    # These are tests of the maximum only. Partial points never reach 100.
    hits = set()
    for i, tag in inputs.items():
        _, length, registered, beam = rows[i][:4]
        if registered or (yard_cap and tag["length_source"] == "yard list"):
            continue
        if beam is None or not 18 <= beam <= beam_top or abs(length - center) > length_window:
            continue
        if drop_subtype and tag["rig_basis"] == "subtype only":
            continue
        if require_explicit and tag["rig_basis"] != "separate evidence":
            continue
        hits.add(i)
    return hits


if __name__ == "__main__":
    for j, center in enumerate((55, 65)):
        assert full(center) == {i for i, r in enumerate(rows) if r[4+j] == 100}
    base = full(55) | full(65)
    for name, options, retained, added in (
        ("Original", {}, 16, 0),
        ("Cap yard lengths", {"yard_cap": True}, 4, 0),
        ("Beam 18–20", {"beam_top": 20}, 6, 0),
        ("Remove subtype only, retain generic dragger", {"drop_subtype": True}, 9, 0),
        ("Also withhold generic dragger", {"require_explicit": True}, 7, 0),
        ("Length within five feet", {"length_window": 5}, 16, 6),
    ):
        a, b = full(55, **options), full(65, **options)
        assert len((a | b) & base) == retained and len((a | b) - base) == added
        print(f"{name}: 55 ft {len(a)}, 65 ft {len(b)}, both {len(a & b)}, "
              f"original retained {retained}, added {added}")
    revise(rows)
    assert full(55) | full(65) == base
    wider = full(55, length_window=5) | full(65, length_window=5)
    assert len(wider - base) == 7
    print("After 11 length checks, five-foot window adds 7.")
