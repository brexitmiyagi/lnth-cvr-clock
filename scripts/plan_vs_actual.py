# Is Lantheus tracking management's 2026 plan? What Q4 has to do, and what neurology looks like if the gap persists.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
proj = {r['franchise']: {int(k): float(v) for k, v in r.items() if k != 'franchise'} for r in csv.DictReader(open(os.path.join(D, 'management_projections.csv')))}
act = {r['franchise']: r for r in csv.DictReader(open(os.path.join(D, 'actuals_9m_2026.csv')))}
for fr in ('prostate', 'neurology', 'definity'):
    nine, q3, plan = float(act[fr]['nine_months_2026_musd']), float(act[fr]['q3_2026_musd']), proj[fr][2026]
    need = plan - nine
    flat = nine + q3
    print(f"{fr:9s} plan 2026 ${plan:,.0f}m, 9M actual ${nine:,.1f}m, Q4 needs ${need:,.1f}m vs Q3 ${q3:,.1f}m; Q4 flat on Q3 gives ${flat:,.1f}m ({(flat/plan-1)*100:+.1f}% vs plan)")
nine, q3 = float(act['neurology']['nine_months_2026_musd']), float(act['neurology']['q3_2026_musd'])
ratio = (nine + q3) / proj['neurology'][2026]
best = max(proj['neurology'][y] * ratio for y in (2028, 2029, 2030))
print(f"If neurology stays {(1-ratio)*100:.0f}% below plan every year, its best 2028-30 year is ${best:,.0f}m: $300m tier {'clears' if best>300 else 'misses'} by {(best/300-1)*100:+.1f}%, $350m tier {'clears' if best>350 else 'misses'} by {(best/350-1)*100:+.1f}%")

# What the 2026 plan implied for the second half, given first-half actuals (9M minus Q3).
for fr in ('prostate', 'neurology', 'definity'):
    nine, q3, plan = float(act[fr]['nine_months_2026_musd']), float(act[fr]['q3_2026_musd']), proj[fr][2026]
    h1 = nine - q3
    h2 = plan - h1
    print(f"{fr:9s} H1 2026 ${h1:,.1f}m, plan implies H2 ${h2:,.1f}m ({(h2/h1-1)*100:+.0f}% on H1), Q3 actual ${q3:,.1f}m vs ${h2/2:,.1f}m a quarter implied")
