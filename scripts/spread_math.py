# What does $102.10 imply? Break-even CVR value and implied completion odds.
import os, csv
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__))
T = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'deal_terms.csv')))}
P, cash, r = T['lnth_close_2026_12_11'], T['cash_per_share'], T['t_bill_6m_2026_12_11']
rtf = T['regulatory_termination_fee_musd'] * 1e6 / T['shares_outstanding_record_date']
print(f"Price ${P:.2f} vs cash ${cash:.2f}: gross cash spread ${cash-P:.2f} ({(cash/P-1)*100:.2f}%)")
print(f"Regulatory reverse termination fee per share: ${rtf:.2f} ({T['regulatory_termination_fee_musd']*1e6/(cash*T['shares_outstanding_record_date'])*100:.1f}% of cash equity value)")
print(f"Cash equity value at $102.50: ${cash*T['shares_outstanding_record_date']/1e9:.2f}bn")
asof = date(2026, 12, 11)
for close in (date(2027, 3, 31), date(2027, 6, 30), date(2027, 8, 2), date(2027, 11, 30)):
    t = (close - asof).days / 365
    need = P * (1 + r * t) - cash
    print(f"close {close}: t={t:.2f}y  T-bill hurdle ${P*(1+r*t):.2f}  CVR must be worth >= ${need:.2f} at 100% completion")
t = (date(2027, 6, 30) - asof).days / 365
fwd = P * (1 + r * t)
print("Implied completion odds, close 2027-06-30 (rows: CVR value at close; cols: break price incl. fee):")
for C in (2.0, 2.37, 3.0, 3.81, 5.0):
    row = []
    for Dn in (T['ms_trading_comps_high'], T['unaffected_close_2026_05_21']):
        D = Dn + rtf
        p = (fwd - D) / (cash + C - D)
        row.append(f"break ${D:.2f}: {p*100:5.1f}%")
    print(f"  CVR ${C:.2f}  " + "   ".join(row))
print(f"Morgan Stanley fee ${T['ms_fee_musd']:.0f}m vs regulatory break fee ${T['regulatory_termination_fee_musd']:.0f}m = {T['ms_fee_musd']/T['regulatory_termination_fee_musd']*100:.0f}%")
