# The spread as an annualized return, and a three-way scenario table on a common date (Nov 30 2027).
import os, csv
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__))
T = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'deal_terms.csv')))}
P, cash, r = T['lnth_close_2026_12_11'], T['cash_per_share'], T['t_bill_6m_2026_12_11']
fee = T['regulatory_termination_fee_musd'] * 1e6 / T['shares_outstanding_record_date']
asof, ontime, late, brk = date(2026, 12, 11), date(2027, 6, 30), date(2027, 11, 30), date(2027, 3, 1)
yrs = lambda a, b: (b - a).days / 365
t = yrs(asof, ontime)
for label, cvr in (('my CVR $2.37', 2.37), ('Morgan Stanley plan at 9.8%, $3.81', 3.81)):
    tot = (cash + cvr) / P - 1
    print(f"Close {ontime}, {label}: total {tot*100:.2f}%, annualized {tot/t*100:.2f}% vs bills {r*100:.2f}% -> pickup {(tot/t-r)*10000:.0f}bp a year")
# common horizon: everything reinvested in bills until Nov 30 2027
H = late
bills = P * (1 + r * yrs(asof, H))
def outcomes(cvr_close, brk_px, disc):
    on = (cash + cvr_close) * (1 + r * yrs(ontime, H))
    lt = cash + cvr_close * (1 + disc) ** yrs(ontime, late)
    bk = brk_px * (1 + r * yrs(brk, H))
    return on, lt, bk
print(f"\nValue on Nov 30 2027 of $102.10 in bills: ${bills:.2f}")
for name, cvr, disc, brk_px in (('my case', 2.37, 0.15, 84.20 + fee), ('plan at 9.8%, break $96', 3.81, 0.098, 94.47 + fee)):
    on, lt, bk = outcomes(cvr, brk_px, disc)
    print(f"{name}: on time ${on:.2f}, late ${lt:.2f}, break ${bk:.2f}")
    for po, pl, pb in ((0.85, 0.10, 0.05), (0.75, 0.15, 0.10), (0.90, 0.08, 0.02)):
        ev = po * on + pl * lt + pb * bk
        print(f"   odds {po:.0%}/{pl:.0%}/{pb:.0%}: expected ${ev:.2f} vs bills ${bills:.2f} ({ev-bills:+.2f})")
