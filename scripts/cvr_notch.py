# Each CVR tier is a cliff. What Curium saves if a franchise lands just under a hurdle,
# against how much revenue it has to lose to get there.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
T = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(D, 'deal_terms.csv')))}
shares = T['shares_outstanding_record_date']
proj = {r['franchise']: {int(k): float(v) for k, v in r.items() if k != 'franchise'} for r in csv.DictReader(open(os.path.join(D, 'management_projections.csv')))}
print(f"Shares at the record date: {shares/1e6:.1f}m, so each $1.00 of CVR is ${shares/1e6:.1f}m")
print(f"Whole CVR at $12.00: ${12*shares/1e6:,.0f}m   in-plan $5.00: ${5*shares/1e6:,.0f}m   prostate $8.00: ${8*shares/1e6:,.0f}m")
# neurology is tested on its best year of 2028-30, so it isn't a single-year cliff; left out here
for fr, yr, hurdle, pay in (('prostate', 2030, 950, 1.0), ('definity', 2030, 400, 1.0)):
    plan = proj[fr][yr]
    gap = plan - hurdle
    print(f"{fr:9s} {yr}: plan ${plan:,.0f}m vs hurdle ${hurdle:,.0f}m -> losing ${gap:,.0f}m of revenue ({gap/plan*100:.1f}%) saves ${pay*shares/1e6:.1f}m of CVR ({pay*shares/1e6/gap:.1f}x the revenue lost)")
