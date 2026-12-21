"""Stress-test approximate reel positions picked visually from the 2009 edit.

Standard Python, no network or video downloads. These are observations in
screen coordinates, not surveyed lengths. Watch links and keyboard seek
instructions are in notes/film.md. Positions are rounded to five pixels.
"""
from itertools import product

# Displayed video width was 1145 px. These are the three plate planes
# estimated by eye near the barrel, not the left and right silhouette limits.
# Each time is an approximate player reading. These samples share one shot.
PICKS = (
    ("02:49", "SBNMS", (310, 625, 920)),
    ("02:52", "SBNMS", (195, 575, 950)),
    ("02:53", "NOAA", (180, 605, 1025)),
)


def fraction(x):
    left, middle, right = x
    if not left < middle < right:
        raise ValueError("Check the order of the three planes")
    return (middle - left) / (right - left)


def limits(x, errors=(50, 25, 50)):
    """Exact extrema within this box, provided the three ranges are disjoint."""
    ranges = [(n-e, n+e) for n, e in zip(x, errors)]
    if any(a[1] >= b[0] for a, b in zip(ranges, ranges[1:])):
        raise ValueError("Overlapping marks")
    # The fraction increases with middle and decreases with both outer
    # positions. Enumerate all eight corners so either sign is tested.
    values = [fraction(q) for q in product(*ranges)]
    return min(values), max(values)


if __name__ == "__main__":
    for t, channel, x in PICKS:
        print(f"{channel:6} {t}   {fraction(x):.1%} of visible span")
        for errors in ((10, 10, 10), (50, 25, 50)):
            low, high = limits(x, errors)
            print(f"  offsets {errors} px   {low:.1%} to {high:.1%}")
    print("Offsets are stress tests. No camera or depth correction is applied.")
