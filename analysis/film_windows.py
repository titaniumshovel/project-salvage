"""Repeat the window-spacing comparison in notes/film.md with Python 3.

AI visual estimates only, no human verification. No network, video files,
or third-party libraries required. A larger value means a smaller apparent
gap relative to the two apparent widths. This cannot give real dimensions,
a total window count or a vessel identity.
"""
import json
from itertools import product
from pathlib import Path

# Screen pixels (x right, y down), clockwise from approximate top left.
# Player 1145 x 644, one camera pass. Times are approximate. Both copies
# have the same sequence here. See the note for links and seek instructions.
FILM = {
    "01:07": [
        [(223, 99), (560, 117), (562, 355), (250, 343)],
        [(756, 150), (1020, 175), (1028, 374), (773, 362)],
    ],
    "01:09": [
        [(30, 240), (368, 262), (370, 508), (45, 480)],
        [(580, 288), (817, 302), (845, 492), (584, 478)],
    ],
}


def samples():
    yield from FILM.items()
    path = Path(__file__).with_name("Pilothouse.json")
    photos = json.loads(path.read_text(encoding="utf-8"))["frame_corners"]
    for letter, name in (("A", "pilotwide"), ("B", "pilotfront")):
        marks = photos[name]
        for i, pair in enumerate(zip(marks, marks[1:]), start=1):
            yield f"{letter}{i}–{letter}{i + 1}", pair


def spacing(xs):
    a, b, c, d = xs
    if not a < b < c < d:
        raise ValueError("The edge order changed. Reduce the displacement.")
    return (b - a) * (d - c) / ((c - a) * (d - b))


def read_pair(pair):
    sides = [(top, bottom) for tl, tr, br, bl in pair
             for top, bottom in ((tl, bl), (tr, br))]
    heights = [end[1] - start[1] for start, end in sides]
    if len(sides) != 4 or min(heights) <= 0:
        raise ValueError("Expected four downward-running window edges.")
    height = sum(heights) / 4

    # Compare like fractions of each marked edge, even on a tilted wall.
    rows = [[a[0] + t * (b[0] - a[0]) for a, b in sides]
            for t in (0, 0.5, 1)]
    # Alternative convention using a single horizontal line, only if it
    # passes through all four marked segments without extrapolation.
    top = max(a[1] for a, b in sides)
    bottom = min(b[1] for a, b in sides)
    shared = None
    if top <= bottom:
        y = (top + bottom) / 2
        shared = spacing([a[0] + (b[0] - a[0]) * (y - a[1]) / h
                          for (a, b), h in zip(sides, heights)])

    def envelope(fraction):
        # Vary all four x positions independently. Within the ordered
        # region, the function is monotone in each of its four arguments.
        shift = fraction * height
        values = [spacing(edge_set) for row in rows
                  for edge_set in product(*[(x - shift, x + shift) for x in row])]
        return min(values), max(values)

    return spacing(rows[1]), shared, envelope(0.05), envelope(0.10)


if __name__ == "__main__":
    print("Pair    Halfway  Same row  ±5% of height  ±10% of height")
    for label, windows in samples():
        mid, common, small, large = read_pair(windows)
        line = "n/a" if common is None else f"{common:.3f}"
        print(f"{label:7} {mid:.3f}    {line:7}   "
              f"{small[0]:.3f}–{small[1]:.3f}    {large[0]:.3f}–{large[1]:.3f}")
