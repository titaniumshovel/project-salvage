"""Reproduce the historical illustrations with Python 3, netCDF4, NumPy and pyproj.
Use python compare.py [folder-of-CDF-files]. Otherwise reads public USGS files in memory.
Enter a local reference latitude and longitude in signed decimal degrees, north and
east positive, separated by a comma. The terminal hides your entry. For a batch
run, pass one line on standard input. The point stays on your computer and is
used only for the local calculations. The downloads use fixed USGS URLs.

The results are illustrations of distances and drift. They do not identify a voyage.
"""
import getpass
import hashlib
from pathlib import Path
import sys
from urllib.request import Request, urlopen
import netCDF4
import numpy as np
from pyproj import Geod, Transformer

# Tabulated western separator ends, IMO A.284(VIII).
# Chart marks use signed minutes after 70 W and 42 N, with west positive.
def point(w, n):
    return -70-w/60, 42+n/60


def local_reference():
    prompt = "Reference latitude, longitude (decimal degrees, west negative): "
    try:
        line = getpass.getpass(prompt) if sys.stdin.isatty() else sys.stdin.readline()
        lat, lon = (float(v) for v in line.split(","))
    except (EOFError, ValueError):
        raise SystemExit("Enter one latitude, longitude pair in decimal degrees.") from None
    if not (40 < lat < 45 and -73 < lon < -65):
        raise SystemExit("Check latitude first and a negative western longitude for the Gulf of Maine.")
    return lon, lat


site = local_reference()
a, b = point(40.7, 21), point(-6.4, 8.5)
geo = Geod(ellps='WGS84')
chart = Transformer.from_crs(4326, 3395, always_xy=True)
delta = np.subtract(chart.transform(*b), chart.transform(*a))
angle = np.arctan2(-delta[1], delta[0])
normal = np.array([np.sin(angle), np.cos(angle)])
offset = np.subtract(chart.transform(*site), chart.transform(*a))
foot = chart.transform(*(chart.transform(*site)-normal*(offset@normal)), direction='INVERSE')
gap = geo.inv(*site, *foot)[2]/1852
print('Angle south of east, center offset in nmi', np.degrees(angle), gap)
for mark, pos in [('Eastern Point', point(39+52.011/60,34+48.635/60)),
                  ('Boston', point(53+24.278/60,19+40.889/60)),
                  ('Race Point', point(14+34.911/60,3+44.434/60))]:
    az, _, distance = geo.inv(*site, *pos)
    print(mark, 'distance nmi, final 8 nmi start (east,north)',
          round(distance/1852,2), round(8*np.sin(np.radians(az)),2),
          round(8*np.cos(np.radians(az)),2))

def compare(path, digest, keys):
    if len(sys.argv)>1:
        raw = (Path(sys.argv[1])/Path(path).name).read_bytes()
    else:
        req = Request("https://stellwagen.er.usgs.gov/DATAFILES/"+path, headers={"User-Agent": "Project Salvage research (https://titaniumshovel.github.io/project-salvage/)"})
        with urlopen(req, timeout=45) as src:
            raw = src.read()
    assert hashlib.sha256(raw).hexdigest() == digest
    with netCDF4.Dataset('meter',memory=raw) as f:
        t = (np.datetime64('1970-01-01')+(np.asarray(f['time'][:],dtype='i8')-2440588).astype('timedelta64[D]')
             +np.asarray(f['time2'][:]).astype('timedelta64[ms]'))
        assert np.all(np.diff(t)==np.timedelta64(1,'h')) and f['depth'][0]==5
        assert all(f[k].units.strip()=='cm/s' for k in keys)
        v = np.column_stack([f[k][:].filled(np.nan).ravel() for k in keys]).astype(float)
        print(path, t[0], t[-1], len(t), 'distance nmi',
              geo.inv(*site, float(f['lon'][0]),float(f['lat'][0]))[2]/1852)
    assert np.isfinite(v).all() and np.max(abs(v))<300
    # Trapezoids at one-hour steps. 1 cm/s for an hour is 36 metres.
    track = np.vstack([[0,0], np.cumsum((v[1:]+v[:-1])*18/1852, axis=0)])
    for h in (1,3,6,12):
        across = (track[h:]-track[:-h]) @ normal
        inbound = (across>=gap-2.5)&(across<=gap-0.5)
        outbound = (across>=gap+0.5)&(across<=gap+2.5)
        print('hours, windows, inbound starts, outbound starts, max toward wreck',
              h,len(across),inbound.sum(),outbound.sum(),round(across.max(),3))
        if h==6:
            # For illustration take the greatest cross-lane displacement in the
            # relevant strip, never the strongest current irrespective of start.
            ids = np.flatnonzero(outbound if outbound.any() else inbound)
            if not ids.size:
                print("No six-hour starts in the selected strips for this reference.")
                continue
            i = ids[np.argmax(across[ids])]
            print('Illustrative start UTC', t[i], across[i])
            print('Hourly east,north nmi from endpoint', (track[i:i+h+1]-track[i+h]).round(3))
            print('Alternates: count inside outbound for heading shifts of +/- 2 deg')
            for shift in (-2,2):
                u=angle+np.radians(shift)
                y=(track[h:]-track[:-h]) @ [np.sin(u),np.cos(u)]
                print(shift,((y>=gap+0.5)&(y<=gap+2.5)).sum())

compare('MBAY_STELL/4391-a1h.cdf','8be991673acc2a85a19fb2d6f07008e00639e7eb54682871dfcef7859d0f68cf',('east','north'))
compare('MBAY_CIRC/3521-A1H.cdf','4bd7a70d55ab43e2ced4e85d3a5d536556992801e085cc8586a978403fd6bbc9',('u_1205','v_1206'))
