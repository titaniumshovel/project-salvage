"""Compare August 2009 archive search windows. Python 3, standard library only.
No network by default. --check-source re-reads both public observations.
The comparison cannot determine a dive date or safety at any dive site.
"""
from pathlib import Path
import argparse,csv,datetime as dt,gzip,io,statistics,urllib.request
from decimal import Decimal,ROUND_HALF_UP

folder=Path(__file__).resolve().parent
sample=folder/'august-2009.csv'
buoy='https://www.ndbc.noaa.gov/data/historical/stdmet/44013h2009.txt.gz'
station=('https://data.neracoos.org/erddap/tabledap/A01_waves.csv?time,longitude,latitude,deployment,'
         'significant_wave_height,significant_wave_height_qc,significant_wave_height_qc_agg,dominant_wave_period,'
         'dominant_wave_period_qc,dominant_wave_period_qc_agg&time%3E=2009-08-01T00:00:00Z&time%3C2009-09-01T00:00:00Z')
fridays=(7,14,21,28)
windows=((6,18),(8,16),(6,12),(12,18),(0,24))
zone=dt.timezone(dt.timedelta(hours=-4))
def parse(boston,massbay):
    rows=[]
    def observe(name,utc,height):
        date=utc.astimezone(zone)
        if date.year==2009 and date.month==8 and date.weekday() in (4,5,6) and date.day>=7:
            rows.append((name,utc.strftime('%Y-%m-%dT%H:%MZ'),date.strftime('%Y-%m-%d %H:%M'),height))
    for line in gzip.decompress(boston).decode('ascii').splitlines():
        if line.startswith('#') or not line.strip():continue
        v=line.split()
        stamp=dt.datetime(*map(int,v[:5]),tzinfo=dt.timezone.utc)
        observe('44013',stamp,v[8] if Decimal(v[8])!=99 else '')
    for row in list(csv.DictReader(io.StringIO(massbay.decode('latin-1'))))[1:]:
        stamp=dt.datetime.strptime(row['time'],'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=dt.timezone.utc)
        quality=row['significant_wave_height_qc']=='0' and row['significant_wave_height_qc_agg']=='1'
        observe('A01',stamp,row['significant_wave_height'] if quality else '')
    return sorted(rows)

def read(url):
    with urllib.request.urlopen(url,timeout=60) as stream:return stream.read()

def med(xs):
    return str(statistics.median(xs).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)) if xs else 'missing'

def check(data):
    assert len(set((s,t) for s,t,_,_ in data))==len(data)
    result=[]
    for station_id in ('44013','A01'):
        for start,end in windows:
            for fri in fridays:
                for day in range(fri,fri+3):
                    values=[Decimal(v)for s,t,d,v in data if s==station_id and v and int(d[8:10])==day and start<=int(d[11:13])<end]
                    result.append((station_id,start,end,day,len(values),med(values)))
    return result

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--check-source',action='store_true')
    args=cli.parse_args()
    with sample.open(newline='')as f:rows=sorted(tuple(r) for r in list(csv.reader(f))[1:])
    if args.check_source:
        original=parse(read(buoy),read(station))
        if original!=rows:raise ValueError('Public data differ from the saved extract. Review the source revisions.')
    print('Station,Start_EDT,End_exclusive_EDT,Day_Aug_2009,Valid_n,Median_significant_wave_height_m')
    for row in check(rows):print(*row,sep=',')
