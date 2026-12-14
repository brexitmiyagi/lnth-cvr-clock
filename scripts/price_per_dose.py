# What happened to Pylarify's net revenue per dose in the first quarter-on-quarter comparison fully off pass-through.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
h = {r['period']: float(r['revenue_musd']) for r in csv.DictReader(open(os.path.join(D, 'pylarify_history.csv')))}
v = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(D, 'price_volume_q4_2025.csv')))}
rev = h['Q4_2025'] / h['Q4_2024'] - 1
vol = v['q4_2025_dose_volume_growth']
print(f"Q4 2025 Pylarify revenue vs Q4 2024: {rev*100:+.1f}%")
print(f"Q4 2025 dose volume (management, approximate): {vol*100:+.0f}%")
print(f"Implied net revenue per dose: {((1+rev)/(1+vol)-1)*100:+.1f}%")
# management only said 'approximately 4%'; an analyst on the call recalled 3%
print(f"  same with 3% volume: {((1+rev)/1.03-1)*100:+.1f}%")
