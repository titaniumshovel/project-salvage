"""Check the timing of the 12 NAGL-97-07 index points against unrelated public dive logs.

Run python3 analysis/check_dive_points.py > results.csv to use the archives online.
For an offline run, supply the folder containing NURTEC.kmz and mb/*.dbf.
Only the comparison project is used. There is no wreck position in this test.
AI analysis awaiting human review.
"""

import argparse
import csv
import io
import struct
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime
from pathlib import Path

INDEX = ('https://lismap.uconn.edu/wp-content/uploads/sites/2333/2019/02/'
         'NURTEC-UConn-Total-Dives-1985-2018.kmz')
BASE = 'https://pubs.usgs.gov/of/1999/of99-439/mbaygis/2_waste/'
PHANTOM = {'1': '926_1ps2', '2': '926_2ps2', '3': '927_1ps2', '4': '928_1ps2'}


def read(folder, name, address):
    if folder:
        return (folder / name).read_bytes()
    request = urllib.request.Request(address, headers={
        'User-Agent': 'ProjectSalvage/1.0 (research; https://titaniumshovel.github.io/project-salvage/)'})
    with urllib.request.urlopen(request, timeout=40) as response:
        data = response.read(8_000_001)
    if len(data) > 8_000_000:
        raise ValueError('Unexpected file size')
    return data


def points(folder):
    with zipfile.ZipFile(io.BytesIO(read(folder, 'NURTEC.kmz', INDEX))) as archive:
        if archive.getinfo('doc.kml').file_size > 24_000_000:
            raise ValueError('Unexpected index size')
        content = archive.read('doc.kml')
    if b'<!DOCTYPE' in content or b'<!ENTITY' in content:
        raise ValueError('Unexpected markup')
    for place in ET.fromstring(content).findall('.//{*}Placemark'):
        fields = {item.get('name'): (item.text or '').strip()
                  for item in place.findall('.//{*}SimpleData')}
        if fields.get('Project_No_') != 'NAGL-97-07':
            continue
        if fields['Dive_System'].startswith('Phantom'):
            # For the first two dives, use morning then afternoon on September 26.
            key = PHANTOM[fields['Dive_No_']]
        elif fields['Dive_System'].startswith('Clelia'):
            number = int(fields['System_Dive_No_'])
            if not 475 <= number <= 482:
                raise ValueError('Unexpected system number')
            key = f'{number}cle'
        else:
            raise ValueError('Unexpected vehicle')
        xy = place.findtext('.//{*}coordinates').split(',')
        yield key, (tuple(round(float(c), 6) for c in xy[:2]),
                    datetime.strptime(fields['Date'], '%m/%d/%Y').date(),
                    float(fields['Dive_Time__hr_']))


def fixes(folder, key):
    area = 'iws' if key in ('482cle', '928_1ps2') else 'bls'
    raw = read(folder, f'mb/{key}.dbf', f'{BASE}{area}/{key}.dbf')
    n, start, width = struct.unpack_from('<IHH', raw, 4)
    fields = [(raw[j:j+11].split(b'\0')[0].decode('ascii'), raw[j+16])
              for j in range(32, start-1, 32)]
    if sum(size for _, size in fields) + 1 != width or start + width*n > len(raw):
        raise ValueError('Invalid dbf layout')
    for i in range(start, start+n*width, width):
        if raw[i:i+1] != b' ':
            raise ValueError('Unexpected record marker')
        entry = {}
        j = i + 1
        for field, size in fields:
            entry[field] = raw[j:j+size].decode('ascii').strip()
            j += size
        stamp = entry['DATE'] + ' ' + str(int(float(entry['TIME']))).zfill(6)
        when = datetime.strptime(stamp, '%m/%d/%y %H%M%S')
        # Use the published file precision, not a field accuracy estimate.
        xy = (float(entry['LONGITUDE']), float(entry['LATITUDE']))
        if xy != tuple(round(c, 6) for c in xy):
            raise ValueError('Check source precision')
        yield when, xy


def compare(folder=None):
    data = dict(points(folder))
    if len(data) != 12:
        raise ValueError('Check project membership')
    for key, (point, day, hours) in sorted(data.items()):
        records = list(fixes(folder, key))
        start = records[0][0]
        if any(a[0] > b[0] for a, b in zip(records, records[1:])):
            raise ValueError('Check time ordering')
        seconds = (records[-1][0] - start).total_seconds()
        if start.date() != day or abs(hours * 3600 - seconds) > 40:
            raise ValueError('Check date, duration and dive pairing')
        hits = [i for i, (_, xy) in enumerate(records) if xy == point]
        coords = {xy for _, xy in records}
        other = sum(p in coords for k, (p, _, _) in data.items() if k != key)
        elapsed = int((records[hits[0]][0] - start).total_seconds()) if hits else None
        yield [key, day, len(records), int(seconds), len(hits),
               hits[0]+1 if hits else '', elapsed,
               round(100*elapsed/seconds, 2) if hits else '', other]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, nargs='?', help='Optional local input directory')
    values = list(compare(parser.parse_args().folder))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['dive', 'date', 'fixes', 'elapsed_seconds', 'matching_fixes',
                     'first_matching_row', 'first_match_seconds', 'first_match_pct',
                     'other_index_points_matched'])
    writer.writerows(values)
