"""Sensitivity check of a proposed 10,000-draw hull compatibility score.

Run with Python and NumPy. This calculation needs no images. All distances
and trapezoid corners are assumptions or manual readings. None of the scores
is a posterior probability or a statistical test of the two vessel lengths.
"""

import numpy as np

SAMPLES = 10_000
LENGTHS = np.arange(45, 86)
BOW = (0, 0.12, 0.42, 0.58)
RATIO = (2.2, 2.7, 3.7, 4.3)


def trapezoid(x, a, b, c, d):
    rising = (x - a) / (b - a + 1e-9)
    falling = (d - x) / (d - c + 1e-9)
    return np.minimum(rising, falling).clip(0, 1)


def trials(seed=123, count=SAMPLES):
    gen = np.random.default_rng(seed)
    # Match the state after 3 earlier map simulations. Their results do
    # not feed this score. Each simulation used 2000 draws of 28 normals.
    gen.standard_normal(3 * 2000 * 28)
    beam = gen.normal(19, 1.5, count).clip(16, 22)
    visibility = gen.uniform(0.75, 1, count)
    width = gen.uniform(52, 62, count)
    stern = gen.uniform(38, 48, count)
    hull = gen.uniform(66, 82, count)
    factor = gen.uniform(1, 1.65, count)
    return beam, visibility, width, stern, hull, factor


def scores(draws, *, fixed=None, bow=BOW, ratio=RATIO, shift=0):
    beam, visibility, width, stern, hull, factor = draws
    if fixed is not None:
        factor = fixed
    beam = beam + shift
    retained = (stern + hull * factor) * visibility * beam / width
    out = []
    for length in LENGTHS:
        missing = length - retained
        fit = trapezoid(missing, -2, 4, 40, 60)
        fraction = trapezoid(missing / length, *bow)
        shape = 1 if ratio is None else trapezoid(length / beam, *ratio)
        out.append(np.mean((fit * fraction * shape) ** (1 / 3)))
    return np.array(out)


def describe(values, cutoff=0.85):
    peak = np.argmax(values)
    band = LENGTHS[values >= cutoff * values[peak]]
    return (LENGTHS[peak], band.min(), band.max(), values[10], values[20])


def run():
    sets = [
        ("Original assumptions B", {}),
        ("Factor 1.00", {"fixed": 1}),
        ("Factor 1.325", {"fixed": 1.325}),
        ("Factor 1.65", {"fixed": 1.65}),
        ("Drop length/beam term", {"ratio": None}),
        ("Width draws minus 1 ft", {"shift": -1}),
        ("Width draws plus 1 ft", {"shift": 1}),
        ("Earlier scoring A", {"fixed": 1, "bow": (0.05, 0.15, 0.40, 0.55)}),
    ]
    print("Case                         Peak  >=85%    55 ft    65 ft")
    draws = trials()
    for label, args in sets:
        peak, lo, hi, a, b = describe(scores(draws, **args))
        print(f"{label:28} {peak:2}    {lo}-{hi}   {a:.5f}  {b:.5f}")
    for t in [0.8, 0.85, 0.9, 0.95]:
        _, lo, hi, *_ = describe(scores(draws), t)
        print(f"Cutoff {t:.0%} of peak gives {lo}-{hi} ft")
    # Compare repeat simulations to the small gap between two scores.
    repeat = np.array([describe(scores(trials(seed)))[3:] for seed in range(40)])
    diff = repeat[:, 1] - repeat[:, 0]
    print(
        "65 minus 55 over seeds 0-39, min, mean, max",
        np.round([diff.min(), diff.mean(), diff.max()], 5),
    )
    print("Seeds with higher score for 65 ft", int((diff > 0).sum()))


if __name__ == "__main__":
    run()
