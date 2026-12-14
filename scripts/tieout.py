# Fails loudly if my rebuild stops matching the filings.
import os, csv, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
out = subprocess.run([sys.executable, os.path.join(HERE, 'cvr_under_plan.py')], capture_output=True, text=True).stdout
assert 'CVR paid under management plan: $5.00 of $12.00' in out, out
assert 'Morgan Stanley got $3.51): $3.50' in out, out  # proxy rounds to $3.51
h = {r['period']: float(r['revenue_musd']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'pylarify_history.csv')))}
assert round((h['2025'] / h['2024'] - 1) * 100, 1) == -6.5
assert round((h['9M2026'] / h['9M2025'] - 1) * 100, 1) == -3.8  # 10-Q prints (3.8)%
import importlib.util
spec = importlib.util.spec_from_file_location('cvr_model', os.path.join(HERE, 'cvr_model.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
assert round(m.model()[2], 2) == 1.77, m.model()[2]
assert round(m.implied_cvr(0.95, 84.20 + 100e6 / 65299875), 2) == 3.15
print('tieout ok')
