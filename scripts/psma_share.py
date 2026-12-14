# Pylarify against Telix's Precision Medicine line (Illuccix + Gozellix, mostly PSMA PET) in the same quarter.
# Telix's line also has small non-PSMA and ex-US pieces, so treat the share as approximate.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'psma_pet_q3.csv'))))
for r in rows:
    p, t = float(r['pylarify_musd']), float(r['telix_precision_medicine_musd'])
    print(f"{r['quarter']}: Pylarify ${p:.1f}m, Telix PM ${t:.0f}m, Pylarify share of the two {p/(p+t)*100:.1f}%")
a, b = rows
pa, ta, pb, tb = (float(a['pylarify_musd']), float(a['telix_precision_medicine_musd']), float(b['pylarify_musd']), float(b['telix_precision_medicine_musd']))
print(f"Combined growth {((pb+tb)/(pa+ta)-1)*100:+.1f}%, Pylarify {(pb/pa-1)*100:+.1f}%, Telix PM {(tb/ta-1)*100:+.1f}%")
