"""Reproduce the November 13–15 outer-beam counts in sonar-comparison.csv.

AI analysis awaiting human review. Python 3.9+ standard library, no network.
With no arguments check the published table only. For a full recount add the
path to disk-1.zip from USGS OFR 98-222 or the extracted directory. Flat
directories of the listed MERGED and MERGED.SS_DATA pairs also work.
The totals describe a test chosen after seeing the original signal.
"""
import argparse
from collections import Counter
import csv
import hashlib
from itertools import combinations, product
from pathlib import Path
import struct
from zipfile import ZipFile

DAYS = {
    317: [101, *range(105, 112), 113, 114],
    318: [120, 121, *range(123, 133)],
    319: list(range(136, 158)),
}
# SHA-256 of concatenated member digests (lowercase hex in filename order).
SIGNATURE = {
    317: "ecb2af55358a343cf04ada00ae0b3d3b3f24276131bfa5a69af944605e682d8c",
    318: "9c064822ac6e1520192d183c26db86eadadd8b6acc010a57de3b2ef254392da9",
    319: "1d387faafba9a2c7dfd2cb5932060962c36552015680807da23b39a4c9cca1b6",
}
KEYS = "eligible eligible_change hits hits_change groups six twelve both".split()
TESTS = list(product(("all", "time"), (-1, -5)))
TABLE = Path(__file__).with_name("sonar-comparison.csv")
TAIL = {121: 8, 147: 5305}


def source(paths, name):
    """Read one local member. ZipFile.read also checks its archive CRC."""
    for path in paths:
        if path.is_file():
            with ZipFile(path) as z:
                if name in z.namelist():
                    return z.read(name)
        else:
            for f in (path / name, path / Path(name).name):
                if f.is_file():
                    return f.read_bytes()
    raise FileNotFoundError(name)


def decode(p, samples, line):
    """HDCS v2 profile, 60 beams. Retain only complete, ordered offsets."""
    assert p[:4] == b"HDCS"
    version, sonar, count, beams, tick = struct.unpack_from(">5I", p, 12)
    assert (version, sonar, beams) == (2, 10, 60)
    assert len(p) == 96 + count * 1232 and tick > 0
    edge = [[], []]
    times, fields = [], []
    previous_end = 0
    for i in range(count):
        pos = 96 + i * 1232
        # Zero-based byte offsets and signed sample codes. The two damaged
        # tails begin with a record that reaches beyond its companion file.
        records = [struct.unpack_from(">iHH", p, pos + 44 + b * 20)
                   for b in range(60)]
        if any(n and (a < 0 or a + n > len(samples)) for a, n, _ in records):
            break
        for a, n, _ in records:
            if n:
                assert a >= previous_end
                previous_end = a + n
        times.append(struct.unpack_from(">i", p, pos)[0] * tick)
        fields.append(p[pos + 24:pos + 26])
        for side, (a, n, center) in enumerate((records[0], records[-1])):
            if not n:
                edge[side].append(None)
                continue
            trace = samples[a:a+n]
            peak = max(trace)
            offsets = [j - center for j, v in enumerate(trace) if v == peak] if peak >= -5 else []
            edge[side].append((peak, offsets))
    assert count - len(times) == TAIL.get(line, 0)
    return edge, times, fields


def measure(trace, times, fields, counts):
    """An empty slot stays empty. Test all valid triples and tied maxima."""
    groups = {k: [] for k in TESTS}
    for i in range(len(trace) - 3):
        values = [x for x in trace[i:i+4] if x is not None]
        if len(values) < 3:
            continue
        short = all(0 < times[t + 1] - times[t] <= 500000 for t in range(i, i+3))
        change = i > 0 and fields[i-1:i+1] == [bytes((238, 202)), bytes((240, 204))]
        for key, totals in counts.items():
            scope, cutoff = key
            if scope == "time" and not short:
                continue
            totals["eligible"] += 1
            totals["eligible_change"] += change
            picks = [offsets for peak, offsets in values if peak >= cutoff]
            if len(picks) < 3:
                continue
            totals["hits"] += 1
            totals["hits_change"] += change
            spans = [(max(p) - min(p), max(map(abs, p)))
                     for triple in combinations(picks, 3) for p in product(*triple)]
            best = min(s for s, _ in spans)
            centered = any(s <= 6 and d <= 12 for s, d in spans)
            # Merge overlapping four-slot windows on this edge and line only.
            runs = groups[key]
            if not runs or i >= runs[-1][0] + 4:
                runs.append((i, best, centered))
            else:
                _, span, near = runs[-1]
                runs[-1] = (i, min(best, span), centered or near)
    for key, runs in groups.items():
        for _, span, near in runs:
            counts[key].update(groups=1, six=int(span <= 6), twelve=int(span <= 12),
                               both=int(near))


def recount(day, paths):
    counts = {key: Counter() for key in TESTS}
    signature = hashlib.sha256()
    nonempty = 0
    for line in DAYS[day]:
        name = f"1994/merged_{day}/STELL_{day}_{line:04}.MERGED"
        p, s = source(paths, name), source(paths, name + ".SS_DATA")
        for member in (p, s):
            signature.update(hashlib.sha256(member).hexdigest().encode("ascii"))
        edges, times, fields = decode(p, memoryview(s).cast("b"), line)
        for trace in edges:
            nonempty += sum(v is not None for v in trace)
            measure(trace, times, fields, counts)
    assert signature.hexdigest() == SIGNATURE[day]
    return counts, nonempty


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so the verification checks run")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path)
    paths = parser.parse_args().paths
    with TABLE.open(encoding="utf-8", newline="") as fp:
        rows = list(csv.DictReader(fp))
    assert len(rows) == 12
    result = {key: Counter() for key in TESTS}
    traces = 0
    for day, lines in DAYS.items():
        date = f"1994-11-{day-304}"
        if paths:
            calculated, n = recount(day, paths)
            traces += n
        for key in TESTS:
            scope, cutoff = key
            row, = [r for r in rows if r["date"] == date and r["scope"] == scope
                    and int(r["threshold"]) == cutoff]
            assert len(lines) == int(row["lines"])
            data = {k: int(row[k]) for k in KEYS}
            assert 0 <= data["both"] <= data["six"] <= data["twelve"] <= data["groups"]
            assert data["groups"] <= data["hits"] <= data["eligible"]
            assert 0 <= data["hits_change"] <= min(data["hits"], data["eligible_change"])
            if paths:
                assert data == {k: calculated[key][k] for k in KEYS}, (date, key)
            result[key].update(data)
    if paths:
        assert traces == 477207
        print("Verified 88 files and 477,207 nonempty edge traces.")
    else:
        print("Checking the published table only. Supply the USGS files for a full recount.")
    expected = [(483486, 1294, 31, 1, 13, 1, 1, 1), (483486, 1294, 274, 2, 96, 4, 12, 3),
                (403328, 1083, 26, 1, 13, 1, 1, 1), (403328, 1083, 216, 2, 89, 3, 9, 2)]
    for key, values in zip(TESTS, expected):
        assert tuple(result[key][k] for k in KEYS) == values
        print(key, dict(result[key]))


if __name__ == "__main__":
    main()
