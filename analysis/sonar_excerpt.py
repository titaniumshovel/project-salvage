"""Rebuild the three signed-byte plots using the location-free 43-sample excerpts.
Run python3 -B analysis/sonar_excerpt.py --check to verify the committed figures.
"""
import argparse
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'sonar'


def render(slot, series):
    # Affine transform of each byte. The zero line and both limits are identical.
    assert len(series) == 43 and -80 <= min(series) and max(series) <= 10
    x = lambda i: 8 + 7 * i
    y = lambda value: 28 - 2 * value
    top = series.index(max(series))
    points = ' '.join(f'{x(i)},{y(v)}' for i, v in enumerate(series))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 310 198" fill="none">
  <title>Ping {slot}, largest signed sample {max(series):+d}</title>
  <path stroke="#4f7870" d="M8 28H302M8 108H302M8 188H302"/>
  <path stroke="#acd0c7" stroke-dasharray="4 5" d="M218 8V188"/>
  <polyline points="{points}" stroke="#dcfb98" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{x(top)}" cy="{y(max(series))}" r="5" fill="#fbfaf5" stroke="#0c3532" stroke-width="2"/>
</svg>
'''


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--check', action='store_true')
    args = cli.parse_args()
    with (HERE / 'sonar-excerpts.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))
    with (HERE / 'sonar-ranks.csv').open(newline='') as f:
        data = list(csv.DictReader(f))
    assert [int(r['sample_relative_to_stored_center']) for r in rows] == list(range(-30, 13))
    assert [r['slot'] for r in data] == list('ABCD')
    for r in data:
        slot = r['slot']
        values = [row['slot_' + slot] for row in rows]
        if slot == 'B':
            assert not any(values) and r['samples'] == '0'
            continue
        series = [int(v) for v in values]
        assert max(series) == int(r['peak_value'])
        svg = render(slot, series)
        path = OUT / f'ping-{slot}.svg'
        if args.check:
            if path.read_text() != svg:
                raise SystemExit('Regenerate ' + path.name)
        else:
            path.write_text(svg)
        print(slot, len(series), max(series))


if __name__ == '__main__':
    main()
