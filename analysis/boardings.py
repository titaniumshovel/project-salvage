"""Recount dated evidence from public extracts. Python 3, offline.

AI analysis. No human has verified the source links or conclusions.
Use Python without -O so all the consistency checks run.
"""
import csv
import json
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import hulls

HERE = Path(__file__).resolve().parent
FIRST = date(2009, 9, 1)
LAST = date(2026, 12, 21)


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as fp:
        return list(csv.DictReader(fp))


def category(row):
    last, activity = row["last_closed_boarding"], row["activity_id"]
    assert bool(last) == bool(activity)
    count = row["closed_boardings_since_2009_09_01"]
    if not row["activity_rows"]:
        assert not any((row["official_number"], row["psix_vessel_id"], last, count))
        return "no usable response"
    assert row["official_number"].isdecimal() and row["psix_vessel_id"].isdecimal()
    assert int(row["activity_rows"]) >= int(count) >= 0
    if not last:
        assert int(count) == 0
        return "no closed boarding"
    day = date.fromisoformat(last)
    assert activity.isdecimal() and int(row["activity_rows"]) > 0
    assert date(1977, 1, 1) <= day <= LAST
    assert (day >= FIRST) == (int(count) > 0)
    if row["official_number"] == "585098":
        # Preserve the underlying PSIX observation. See notes/boardings.md.
        assert (row["psix_vessel_id"], last, activity, count) == ("151917", "2012-05-15", "4312204", "1")
        return "conflict"
    return "later" if day >= FIRST else "only earlier"


def check_expectation(row):
    """Recount each returned activity without treating other event types as boardings."""
    events = read("expectation-events.csv")
    assert row["sample_index"] == "275" and row["batch"] == "prior"
    assert len(events) == int(row["activity_rows"]) == 31
    assert len({v["activity"] for v in events}) == 31
    assert [int(v["xml_record"]) for v in events] == list(range(1, 32))
    closed = []
    for v in events:
        assert v["number"] == row["official_number"] == "602888"
        assert v["vessel_id"] == row["psix_vessel_id"] == "167677"
        day = date.fromisoformat(v["date_as_filed"])
        assert day <= LAST
        if v["kind"] == "Boarding" and v["process"] == "Closed":
            assert v["later_boarding"] == ("yes" if day >= FIRST else "earlier")
            closed.append((day, v["activity"]))
        else:
            assert v["later_boarding"] == "other type"
    later = sorted((d, a) for d, a in closed if d >= FIRST)
    assert len(closed) == 21
    assert len(later) == int(row["closed_boardings_since_2009_09_01"]) == 12
    assert later[0] == (date(2010, 3, 25), "3703251")
    assert later[-1] == (date(2022, 5, 17), "7453414")
    assert later[-1] == (date.fromisoformat(row["last_closed_boarding"]), row["activity_id"])


def check_ledger(samples, info, final_group):
    """Reconcile every later activity with the dated row, including the disputed one."""
    events = read("later-boardings.csv")
    assert len(events) == len({e["activity_id"] for e in events}) == 4716
    grouped = defaultdict(set)
    for e in events:
        i = int(e["sample_index"])
        assert 0 <= i < len(samples) and e["activity_id"].isdecimal()
        r = samples[i]
        for field in ("official_number", "psix_vessel_id"):
            assert r[field] == e[field]
        day = e["boarding_date"]
        assert FIRST <= date.fromisoformat(day) <= LAST
        assert r["result"] in {"later", "conflict"}
        assert e["retained"] == ("yes" if r["result"] == "later" else "conflict")
        grouped[i].add((day, e["activity_id"]))
    assert sum(e["retained"] == "yes" for e in events) == 4715
    audit = read("boarding-review.csv")
    assert len(audit) == len(samples)
    before, changed, stern = Counter(), Counter(), Counter()
    added = broad = multi = exact = 0
    for i, (r, a) in enumerate(zip(samples, audit)):
        assert int(a["sample_index"]) == i
        current, prior = a["current_result"], a["previous_result"]
        assert r["result"] == current
        before[prior] += 1
        entries = grouped[i]
        assert len(entries) == int(r["closed_boardings_since_2009_09_01"] or 0)
        if entries:
            assert max(day for day, _ in entries) == r["last_closed_boarding"]
            assert (r["last_closed_boarding"], r["activity_id"]) in entries
        if r["batch"] == "last 109":
            assert entries == final_group[i]
        if current != prior:
            assert prior == "no usable response" and r["batch"] == "prior"
            changed[current] += 1
            added += len(entries)
            if current == "later":
                assert info["sample"][i][0] != "stern"
                broad += 1
        assert a["matched_key"] == ("1" if r["psix_vessel_id"] else "0")
        assert int(a["US_profiles"]) >= int(a["matched_key"])
        exact += int(a["matched_key"])
        multi += int(a["US_profiles"]) > 1
        assert a["stern_subtype"] in {"yes", "no", "unknown"}
        assert (a["stern_subtype"] == "unknown") == (not r["psix_vessel_id"])
        if a["stern_subtype"] == "yes":
            assert info["sample"][i][0] == "stern"
            stern[current] += 1
    assert (exact, multi) == (470, 99)
    assert before == {"later": 315, "conflict": 1, "only earlier": 27, "no closed boarding": 63, "no usable response": 69}
    assert changed == {"later": 54, "only earlier": 5, "no closed boarding": 5}
    assert added == 627 and broad == 54
    assert sum(stern.values()) == 73 and stern["later"] == 68
    assert sum(r["result"] == "later" for r in samples) - stern["later"] == 301
    print("Newly assessed", sum(changed.values()), "with", added, "later activities")
    print("Full timeline", len(events), "distinct IDs including one conflict")


def recount():
    samples = read("boardings.csv")
    check_expectation(samples[275])
    original = (HERE.parent / "hulls" / "observations.js").read_text(encoding="utf-8")
    info = json.loads(original.split("=", 1)[1].strip().rstrip(";"))
    assert len(samples) == info["cohort"] == 475
    for example in info["examples"]:
        if example["row"] < len(samples):
            entry = samples[example["row"]]
            if entry["official_number"]:
                assert entry["official_number"] == example["number"]
    for column in ("official_number", "psix_vessel_id", "activity_id"):
        ids = [r[column] for r in samples if r[column]]
        assert len(ids) == len(set(ids))
    events = read("last-109-events.csv")
    by_index = defaultdict(set)
    assert len(events) == len({r["activity_id"] for r in events}) == 1272
    for event in events:
        index = int(event["sample_index"])
        assert 0 <= index < len(samples) and samples[index]["batch"] == "last 109"
        assert FIRST <= date.fromisoformat(event["boarding_date"]) <= LAST
        by_index[index].add((event["boarding_date"], event["activity_id"]))
    check_ledger(samples, info, by_index)
    total, final = Counter(), Counter()
    for index, row in enumerate(samples):
        assert int(row["sample_index"]) == index
        outcome = category(row)
        assert outcome == row["result"]
        total[outcome] += 1
        if row["batch"] == "last 109":
            group = by_index[index]
            assert len(group) == int(row["closed_boardings_since_2009_09_01"])
            if group:
                assert max(day for day, _ in group) == row["last_closed_boarding"]
                assert (row["last_closed_boarding"], row["activity_id"]) in group
            final[outcome] += 1
        else:
            assert row["batch"] == "prior"
    assert total == {"later": 369, "conflict": 1, "only earlier": 32, "no closed boarding": 68, "no usable response": 5}
    assert total["later"] - final["later"] == 274
    assert len(samples) - total["later"] == 106
    assert sum(bool(r["last_closed_boarding"]) and int(r["closed_boardings_since_2009_09_01"]) > 0 for r in samples) == 370
    stern = [r for r, values in zip(samples, info["sample"]) if values[0] == "stern"]
    assert len(stern) == 93 and sum(r["result"] == "later" for r in stern) == 72
    assert final == {"later": 95, "only earlier": 7, "no closed boarding": 7}
    lengths = read("last-109-lengths.csv")
    assert len({v["sample_index"] for v in lengths}) == len(lengths) == 14
    changed, scores = 0, 0
    for v in lengths:
        idx = int(v["sample_index"])
        assert v["measurement"] == "Hull(Overall) Formal" and samples[idx]["batch"] == "last 109"
        old = info["sample"][idx]
        assert old[0] == "missing"
        if v["overall_beam_ft"]:
            assert float(v["overall_beam_ft"]) == old[3]
        revised = [old[0], float(v["overall_ft"]), False, old[3]]
        changed += revised[1] != old[1]
        scores += any(hulls.support(old, c)[0] != hulls.support(revised, c)[0] for c in (55, 65))
        assert all(hulls.support(revised, c)[0] < 100 for c in (55, 65))
    assert (changed, scores) == (2, 7)
    assert sum(r["activity_rows"] == "0" for r in samples if r["result"] == "no closed boarding") == 37
    print("Lengths with a numerical change", changed, "and rows with a score change", scores)
    print("All 475", dict(total))
    print("Final 109", dict(final))
    print("Distinct later boarding activities in the final group", len(events))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks")
    recount()
