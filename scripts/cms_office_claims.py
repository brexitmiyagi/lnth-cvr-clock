# How big is Medicare's office / imaging-center channel for Pylarify? Pass-through doesn't apply there.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
c = [r for r in csv.DictReader(open(os.path.join(D, 'cms_office_claims.csv')))]
h = {r['period']: float(r['revenue_musd']) for r in csv.DictReader(open(os.path.join(D, 'pylarify_history.csv')))}
for r in c:
    allowed = float(r['units_mci']) * float(r['avg_medicare_allowed_per_unit']) / 1e6
    per_scan = float(r['units_mci']) / float(r['bene_day_services'])
    line = f"{r['year']} {r['product']:9s} office/IDTF: {int(r['bene_day_services']):,} patient-days, {per_scan:.1f} mCi per scan, Medicare allowed ${allowed:,.1f}m"
    if r['product'] == 'Pylarify':
        line += f" = {allowed/h[r['year']]*100:.1f}% of Pylarify revenue (${h[r['year']]:,.0f}m), an upper bound if centers buy below what Medicare allows"
    print(line)
p23 = [r for r in c if r['year']=='2023' and r['product']=='Pylarify'][0]
p24 = [r for r in c if r['year']=='2024' and r['product']=='Pylarify'][0]
print(f"Pylarify office patient-days 2023 -> 2024: {(int(p24['bene_day_services'])/int(p23['bene_day_services'])-1)*100:+.1f}%")
tot24 = sum(int(r['bene_day_services']) for r in c if r['year']=='2024')
print(f"Pylarify share of 2024 Medicare office PSMA patient-days (four agents): {int(p24['bene_day_services'])/tot24*100:.1f}%")
