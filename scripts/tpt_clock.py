# Pylarify's revenue around its pass-through expiry, and how big a 2030 drop the CVR's first prostate tier can absorb.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
h = {r['period']: float(r['revenue_musd']) for r in csv.DictReader(open(os.path.join(D, 'pylarify_history.csv')))}
print(f"2024 -> 2025 (TPT expired 2024-12-31): {(h['2025']/h['2024']-1)*100:+.1f}%")
print(f"9M 2025 -> 9M 2026: {(h['9M2026']/h['9M2025']-1)*100:+.1f}%")
proj = {r['franchise']: {int(k): float(v) for k, v in r.items() if k != 'franchise'} for r in csv.DictReader(open(os.path.join(D, 'management_projections.csv')))}
pr = proj['prostate']
print(f"Plan 2029 -> 2030: {(pr[2030]/pr[2029]-1)*100:+.1f}%")
print(f"Largest 2030 drop from plan 2029 that still clears $950m: {(1-950/pr[2029])*100:.1f}%")
print(f"2030 if a 2025-sized drop repeats from plan 2029: ${pr[2029]*h['2025']/h['2024']:,.0f}m")

# Every PSMA pass-through window I could date, and its length.
from datetime import date
for r in csv.DictReader(open(os.path.join(D, 'pass_through_windows.csv'))):
    a, b = date.fromisoformat(r['tpt_start']), date.fromisoformat(r['tpt_end'])
    print(f"{r['agent']:15s} {a} to {b}: {((b - a).days + 1) / 365.25:.2f} years ({r['note']})")
