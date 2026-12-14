# How much protection each clock leaves before the CVR's 2030 test year.
import os, csv
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__))
test = date(2030, 1, 1)
for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'protection_clocks.csv'))):
    end = date.fromisoformat(r['end'])
    gap = (test - end).days / 365.25
    print(f"{r['clock']:45s} ends {end}  -> {gap:4.1f} years before 1 Jan 2030 ({r['note']})")
