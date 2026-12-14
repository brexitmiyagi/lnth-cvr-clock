# Values each CVR tier from evidence instead of a coin flip, then compares with what the stock price implies.
#
# One rule for all three franchises: scale management's plan by how 2026 is tracking against the 2026 plan,
#   using the first three quarters plus a fourth quarter extended on each line's own Q1-Q3 trend.
#   Neurology has added about $5m a quarter, so its Q4 is extended upward. Prostate and Definity are roughly flat.
# Prostate: the only subsidy cliff we have seen is Pylarify's 2024 -> 2025 drop (-6.5%, blended across every
#   setting and payer, so it already carries the real hospital-Medicare share). TruVu's window shuts Sep 30 2029,
#   so 2029 -> 2030 is the same kind of year. I centre the 2030 drop on that 6.5% with a 3-point standard deviation.
# Neurology: start from the 2026 run rate (9M actual plus a flat Q4) and grow it along management's own path.
#   Tested on the best year of 2028-30. Standard deviation 15% in log terms, since Tauklarify's launch is undecided.
# Definity: tracking plan in 2026, so centred on the plan's $408m with a 4% standard deviation.
# Payment dates follow the CVR agreement (Annex B, 'Milestone Payment Date'): no later than March 31 of the year after
# the test year. All in-model tiers are tested on 2030, so I discount from March 31 2031 to the June 30 2027 close.
import os, csv, math
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
T = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(D, 'deal_terms.csv')))}
proj = {r['franchise']: {int(k): float(v) for k, v in r.items() if k != 'franchise'} for r in csv.DictReader(open(os.path.join(D, 'management_projections.csv')))}
act = {r['franchise']: r for r in csv.DictReader(open(os.path.join(D, 'actuals_9m_2026.csv')))}
h = {r['period']: float(r['revenue_musd']) for r in csv.DictReader(open(os.path.join(D, 'pylarify_history.csv')))}
N = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
CLOSE = date(2027, 6, 30)

Q = {r['franchise']: [float(r['q1_2026_musd']), float(r['q2_2026_musd']), float(r['q3_2026_musd'])] for r in csv.DictReader(open(os.path.join(D, 'quarterly_2026.csv')))}

def q4_trend(fr):
    q = Q[fr]
    return q[2] + ((q[1] - q[0]) + (q[2] - q[1])) / 2

def track(fr):
    return (sum(Q[fr]) + q4_trend(fr)) / proj[fr][2026]

def exit_vs_2027(fr):
    # alternative: Q4 trend annualized, against the 2027 plan
    return 4 * q4_trend(fr) / proj[fr][2027]

def model(cliff=None, cliff_sd=0.03, neuro_scale=None, neuro_sd=0.15, defn_sd=0.04, rate=0.15, pro_scale=None, defn_scale=None):
    if cliff is None:
        cliff = 1 - h['2025'] / h['2024']                      # 6.5%
    if neuro_scale is None:
        neuro_scale = track('neurology')
    if pro_scale is None:
        pro_scale = track('prostate')
    if defn_scale is None:
        defn_scale = track('definity')
    out = []
    # prostate 2030 = plan 2029 x (1 - drop), drop ~ N(cliff, cliff_sd)
    p29 = proj['prostate'][2029] * pro_scale
    for hurdle, pay in ((950, 1), (1100, 1), (1200, 2), (1500, 2), (1750, 2)):
        need = 1 - hurdle / p29                                # biggest drop that still clears
        out.append(('prostate', hurdle, pay, N((need - cliff) / cliff_sd), 2030))
    best = max(proj['neurology'][y] for y in (2028, 2029, 2030)) * neuro_scale
    for hurdle, pay in ((300, 2), (350, 1)):
        out.append(('neurology', hurdle, pay, N(math.log(best / hurdle) / neuro_sd), 2030))
    d30 = proj['definity'][2030] * defn_scale
    out.append(('definity', 400, 1, N((d30 - 400) / (d30 * defn_sd)), 2030))
    pv = sum(pay * p / (1 + rate) ** ((date(y + 1, 3, 31) - CLOSE).days / 365.25) for _, _, pay, p, y in out)
    nominal = sum(pay * p for _, _, pay, p, _ in out)
    return out, nominal, pv

def implied_cvr(p, brk, r=None):
    P, cash = T['lnth_close_2026_12_11'], T['cash_per_share']
    if r is None:
        r = T['t_bill_6m_2026_12_11']
    fwd = P * (1 + r * (CLOSE - date(2026, 12, 11)).days / 365)
    return (fwd - (1 - p) * brk) / p - cash

if __name__ == '__main__':
    fee = T['regulatory_termination_fee_musd'] * 1e6 / T['shares_outstanding_record_date']
    tiers, nom, pv = model()
    for f, hd, pay, p, y in tiers:
        print(f"{f:9s} > ${hd:,}m  ${pay:.2f}  probability {p*100:5.1f}%")
    print(f"Q4 trend: prostate ${q4_trend('prostate'):.1f}m, neurology ${q4_trend('neurology'):.1f}m, definity ${q4_trend('definity'):.1f}m")
    print(f"2026 tracking vs plan: prostate {track('prostate'):.3f}, neurology {track('neurology'):.3f}, definity {track('definity'):.3f}")
    print(f"Model CVR: expected nominal ${nom:.2f}, PV at close (15%) ${pv:.2f}, PV at 9.8% ${model(rate=0.098)[2]:.2f}")
    print("\nCVR value the price implies (close Jun 30 2027):")
    for p in (0.90, 0.95, 0.98):
        print(f"  {p:.0%} odds: break ${84.20+fee:.2f} -> ${implied_cvr(p, 84.20+fee):.2f}   break ${94.47+fee:.2f} -> ${implied_cvr(p, 94.47+fee):.2f}")
    base_gap = implied_cvr(0.95, 84.20 + fee) - pv
    print(f"\nGap at 95% odds and ~$86 break: implied ${implied_cvr(0.95, 84.20+fee):.2f} vs model ${pv:.2f} = ${base_gap:.2f} a share ({base_gap/T['lnth_close_2026_12_11']*100:.1f}% of the price)")
    print("\nSensitivity of the gap (implied minus model), low / high:")
    rows = [
        ('Discount rate 9.8% / 20%', implied_cvr(0.95, 84.20+fee) - model(rate=0.098)[2], implied_cvr(0.95, 84.20+fee) - model(rate=0.20)[2]),
        ('Closing odds 98% / 90%', implied_cvr(0.98, 84.20+fee) - pv, implied_cvr(0.90, 84.20+fee) - pv),
        ('Break price $96 / $86', implied_cvr(0.95, 94.47+fee) - pv, base_gap),
        ('Prostate 2030 drop 4.2% (plan) / 9%', implied_cvr(0.95, 84.20+fee) - model(cliff=0.042)[2], implied_cvr(0.95, 84.20+fee) - model(cliff=0.09)[2]),
        ('Neurology at plan / 75% of plan', implied_cvr(0.95, 84.20+fee) - model(neuro_scale=1.0)[2], implied_cvr(0.95, 84.20+fee) - model(neuro_scale=0.75)[2]),
        ('Neurology momentum, exit rate vs 2027 plan', implied_cvr(0.95, 84.20+fee) - model(neuro_scale=exit_vs_2027('neurology'))[2], base_gap),
        ('Neurology spread 25% / 15% (log)', implied_cvr(0.95, 84.20+fee) - model(neuro_sd=0.25)[2], base_gap),
        ('Definity spread 2% / 6%', implied_cvr(0.95, 84.20+fee) - model(defn_sd=0.02)[2], implied_cvr(0.95, 84.20+fee) - model(defn_sd=0.06)[2]),
    ]
    for name, lo, hi in sorted(rows, key=lambda r: -abs(r[2] - r[1])):
        print(f"  {name:38s} ${lo:5.2f} / ${hi:5.2f}   (swing ${abs(hi-lo):.2f})")
    print("\nRequired return instead of bills (95% odds, ~$86 break): implied CVR")
    for rr in (0.0455, 0.07, 0.10):
        print(f"  {rr*100:.2f}%: ${implied_cvr(0.95, 84.20+fee, rr):.2f}  gap ${implied_cvr(0.95, 84.20+fee, rr)-pv:.2f}")
    bull = model(neuro_scale=1.0, cliff=0.042, rate=0.098, defn_scale=1.0)[2]
    print(f"\nBull combination (neurology at plan, 4.2% prostate drop, 9.8%): model ${bull:.2f}; implied at 98%/$96 ${implied_cvr(0.98, 94.47+fee):.2f}")
