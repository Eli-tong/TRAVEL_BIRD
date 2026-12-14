"""Offline cross-check for the original W3 v3 scenario snapshot. Python 3 standard library."""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from csv import DictReader
from statistics import median
from math import isclose

root = Path(__file__).resolve().parent
with (root / 'XJTLU_directory_20261213.csv').open(encoding='utf-8-sig') as f:
    rows = list(DictReader(f))
members = {x['id']: int(x['member_slots']) for x in rows}
assert len(rows) == len(members) == len({x['profile_url'] for x in rows}) == 311
assert len({x['list_url'] for x in rows}) == 32
for city in ['太仓', '苏州']:
    counts = [members[x['id']] for x in rows if x['campus'] == city]
    core = [members[x['id']] for x in rows if x['campus'] == city and
            x['category'] not in {'其他', '办公室', '功能性组织', '校队'}]
    print(city, 'entries, slots, median, max, >=100, zeros, ones:',
          len(counts), sum(counts), median(counts), max(counts),
          sum(n >= 100 for n in counts), counts.count(0), counts.count(1))
    print('  five categories: count, median:', len(core), median(core))
    if city == '太仓':
        print('  largest 24:', sum(sorted(counts, reverse=True)[:24]))

with ZipFile(root / 'W3_Market_Analysis_v3.xlsx') as z:
    def sheet(n):
        tree = ET.fromstring(z.read('xl/worksheets/sheet%d.xml' % n))
        return {c.get('r'): c.findtext('{*}v') for c in tree.findall('.//{*}c')}
    model, clubs = sheet(5), sheet(7)
def verify(data, ref, expected):
    if not isclose(float(data[ref]), expected, abs_tol=1e-9):
        raise ValueError((ref, data[ref], expected))
ids = ['T040','T031','T039','T050','S095','S053','S088','S092']
for i, key in enumerate(ids, 3):
    verify(clubs, 'C'+str(i), members[key])
# Selected clubs, eligibility, fit, open, rounds, start meal, album given start
cases = [(2,.50,.05,.25,1,.25,.20), (4,.75,.10,.50,3,.40,.25), (8,1,.15,.60,8,.50,1/3)]
for col, flag, params in zip('BCD','DEF',cases):
    size, eligible, fit, opening, waves, start, save = params
    seats = sum(members[key] for key in ids[:size])
    for i in range(8):
        verify(clubs, flag+str(i+3), int(i < size))
    available = min(15599, seats * eligible * .80)
    matched = available * fit
    opens = min(matched * opening, 6 * 6 * waves)
    result = {3:21357700*fit, 4:15599*fit, 5:opens*start*save,
              13:seats, 16:matched, 17:available, 25:opens}
    for row, value in result.items():
        verify(model, col+str(row), value)
    print(col, 'slots, matched, opens, first saves:', seats, round(matched,4),
          round(opens,4), round(result[5],6))
verify(model,'C33',60)
verify(model,'C35',2000)
verify(model,'D35',500)
for size, expected in [(4,(.408,1.632,2.04)), (8,(.975,3.9,4.875))]:
    seats = sum(members[key] for key in ids[:size])
    rates = [.75*.8*.1*.5*.4*.25, .8*.15*.6*.5/3, .15*.6*.5/3]
    assert all(isclose(seats*r,v) for r,v in zip(rates,expected))
    print('Stress test:', size, [round(seats*r,3) for r in rates])
assert isclose(6/(325*.8*.6/6), 3/13)
print('The frozen directory and the original workbook results agree.')
