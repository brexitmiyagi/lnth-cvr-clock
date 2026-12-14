# What Medicare pays hospitals per millicurie for each PSMA agent, on and off pass-through (OPPS Addendum B).
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
rows = {r['hcpcs']: r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'opps_addendum_b_psma.csv')))}
for c, r in rows.items():
    print(f"{r['product']:9s} July 2026 {r['si_jul_2026']} ${float(r['rate_per_mci_jul_2026']):8.2f}   proposed 2027 {r['si_2027_proposed']} ${float(r['rate_per_mci_2027_proposed']):8.2f}")
p = rows['A9608']
print(f"Posluma losing pass-through: {(float(p['rate_per_mci_2027_proposed'])/float(p['rate_per_mci_jul_2026'])-1)*100:+.1f}% per millicurie")
g, i = rows['A9616'], rows['A9596']
print(f"Gozellix (on pass-through) vs Illuccix (off), same molecule, July 2026: {float(g['rate_per_mci_jul_2026'])/float(i['rate_per_mci_jul_2026']):.2f}x per millicurie")
