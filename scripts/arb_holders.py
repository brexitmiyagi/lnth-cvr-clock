# How much of Lantheus did event-driven funds hold at Sep 30 2026? The classification is mine.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
T = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(D, 'deal_terms.csv')))}
rows = list(csv.DictReader(open(os.path.join(D, 'arb_holders_13f_2026q3.csv'))))
tot = sum(float(r['shares_2026_09_30']) for r in rows)
arb = sum(float(r['shares_2026_09_30']) for r in rows if r['my_classification'] in ('merger arbitrage',))
print(f"{len(rows)} event-driven or multi-strategy holders in the top 60: {tot/1e6:.1f}m shares, {tot/T['shares_outstanding_record_date']*100:.1f}% of {T['shares_outstanding_record_date']/1e6:.1f}m")
print(f"Dedicated merger-arb funds alone: {arb/1e6:.1f}m shares, {arb/T['shares_outstanding_record_date']*100:.1f}%")
print("35% of the CVRs is about", f"{0.35*T['shares_outstanding_record_date']/1e6:.1f}m")
