"""Rebuild the frozen Census H-1 snapshot; never splice dollar bases or drop variants."""
import collections
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import openpyxl

ROOT=Path(__file__).resolve().parents[1]
HEADER=['Year','Number (thousands)','Lowest','Second','Third','Fourth','Top 5 percent']
SOURCE='https://www2.census.gov/programs-surveys/cps/tables/time-series/historical-income-households/h01ar.xlsx'

def build():
    blob=(ROOT/'archive/h01ar.xlsx').read_bytes()
    workbook=openpyxl.load_workbook(io.BytesIO(blob),data_only=True)
    source=list(workbook.active.values)
    assert '1967 to 2025' in source[1][0], 'Source coverage changed: review new vintage and update metadata first'
    starts=[i for i,row in enumerate(source) if row[0]=='2025 Dollars']
    assert len(starts)==1, 'Expected exactly one 2025-dollar section'
    start=starts[0]
    assert source[start+1][0:2]==('Year','Number (thousands)')
    assert source[start+2][2:6]==('Lowest','Second','Third','Fourth')
    rows=[];labels=[]
    for row in source[start+3:]:
        if row[0] is None:continue
        label=str(row[0]);match=re.fullmatch(r'(\d{4})(?:\s*\(\d+\))*',label)
        assert match, f'Unexpected source year label: {label}'
        year=int(match[1]);values=row[1:7]
        assert len(row)==7 and all(isinstance(v,(int,float)) and v>0 for v in values), f'Invalid values: {row}'
        assert all(a<b for a,b in zip(values[1:],values[2:])), f'Non-increasing thresholds: {row}'
        rows.append([year,*values]);labels.append([len(rows),year,label])
    assert len(rows)==61 and set(r[0] for r in rows)==set(range(1967,2026)), 'Incomplete source history'
    counts=collections.Counter(r[0] for r in rows)
    assert {y:n for y,n in counts.items() if n>1}=={2017:2,2013:2}, 'Source methodology variants changed'
    baseline=subprocess.run(['git','show','HEAD:data/household-income-us-historical.csv'],cwd=ROOT,text=True,capture_output=True,check=True).stdout
    previous=list(csv.DictReader(io.StringIO(baseline)))
    assert list(previous[0])==HEADER, 'Published columns changed'
    old_counts=collections.Counter(int(re.match(r'\d{4}',r['Year'])[0]) for r in previous)
    assert not old_counts-counts, 'Refresh would lose published years or methodology variants'
    assert len(rows)>=len(previous), 'Refresh would shrink the data'
    for path,header,records in [('data/household-income-us-historical.csv',HEADER,rows),('data/source-year-labels.csv',['Row','Year','Source label'],labels)]:
        with (ROOT/path).open('w',newline='') as f:
            writer=csv.writer(f,lineterminator='\n');writer.writerow(header);writer.writerows(records)
    print(f'{len(previous)} -> {len(rows)} rows; seven main columns unchanged; all historical year multiplicities retained; 2025 dollars throughout')

if __name__=='__main__':build()
