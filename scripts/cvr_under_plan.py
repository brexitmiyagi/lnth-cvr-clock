# Which CVR tiers does Lantheus's own plan (DEFM14A) clear, by how much, and what is that worth?
import os, csv
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
proj = {r['franchise']: {int(k): float(v) for k, v in r.items() if k != 'franchise'} for r in csv.DictReader(open(os.path.join(D, 'management_projections.csv')))}
tiers = list(csv.DictReader(open(os.path.join(D, 'cvr_tiers.csv'))))
pays = []  # (year achieved, amount)
inside = 0.0
for t in tiers:
    f, h, p = t['franchise'], float(t['hurdle_musd']), float(t['payment'])
    yrs = [int(y) for y in t['test_years'].split('|')]
    hit = [y for y in yrs if proj[f][y] > h]
    best = max(proj[f][y] for y in yrs)
    head = best / h - 1
    if hit:
        inside += p
        pays.append((min(hit), p))
    print(f"{f:9s} > ${h:,.0f}m  ${p:.2f}  plan best {best:,.0f}  headroom {head*100:+.1f}%  {'PAYS ' + str(min(hit)) if hit else 'needs beat'}")
print(f"CVR paid under management plan: ${inside:.2f} of $12.00")
def pv(asof, rate):
    return sum(a / (1 + rate) ** ((date(y, 12, 31) - asof).days / 365.25) for y, a in pays)
print(f"PV at 2026-07-31, 9.8% (Morgan Stanley got $3.51): ${pv(date(2026,7,31), 0.098):.2f}")
for r in (0.098, 0.15, 0.20):
    print(f"PV at assumed close 2027-06-30, {r*100:.1f}%: ${pv(date(2027,6,30), r):.2f}")

# A rougher case: tiers the plan clears by under 5% are coin flips, tiers above the plan pay nothing.
coin = []
for t in tiers:
    f, h, p = t['franchise'], float(t['hurdle_musd']), float(t['payment'])
    yrs = [int(y) for y in t['test_years'].split('|')]
    hit = [y for y in yrs if proj[f][y] > h]
    if not hit:
        continue
    head = max(proj[f][y] for y in yrs) / h - 1
    coin.append((min(hit), p * (0.5 if head < 0.05 else 1.0)))
for r in (0.098, 0.15):
    v = sum(a / (1 + r) ** ((date(y, 12, 31) - date(2027, 6, 30)).days / 365.25) for y, a in coin)
    print(f"Coin-flip case, PV at 2027-06-30, {r*100:.1f}%: ${v:.2f} (nominal ${sum(a for _, a in coin):.2f})")

# Same rough case, but with neurology scaled down by its 2026 shortfall against plan
# (9M actual plus a flat Q4, from actuals_9m_2026.csv). Tiers then judged on the scaled numbers.
act = {r['franchise']: r for r in csv.DictReader(open(os.path.join(D, 'actuals_9m_2026.csv')))}
n = act['neurology']
ratio = (float(n['nine_months_2026_musd']) + float(n['q3_2026_musd'])) / proj['neurology'][2026]
scaled = {k: dict(v) for k, v in proj.items()}
scaled['neurology'] = {y: v * ratio for y, v in proj['neurology'].items()}
coin2 = []
for t in tiers:
    f, h, p = t['franchise'], float(t['hurdle_musd']), float(t['payment'])
    yrs = [int(y) for y in t['test_years'].split('|')]
    hit = [y for y in yrs if scaled[f][y] > h]
    if not hit:
        continue
    head = max(scaled[f][y] for y in yrs) / h - 1
    coin2.append((min(hit), p * (0.5 if head < 0.05 else 1.0)))
v = sum(a / 1.15 ** ((date(y, 12, 31) - date(2027, 6, 30)).days / 365.25) for y, a in coin2)
print(f"Coin-flip case with neurology at {ratio*100:.0f}% of plan, PV at 2027-06-30, 15.0%: ${v:.2f} (nominal ${sum(a for _, a in coin2):.2f})")
