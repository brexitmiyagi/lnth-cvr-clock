# Who is funding the deal and who owns the stock.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'holders_and_financing.csv'))))
g = {(r['item'], r['date']): r['value'] for r in R}
far = float(g[('Farallon Capital Management shares', '2026-06-30')]) - float(g[('Farallon Capital Management shares', '2026-09-30')])
print(f"Farallon sold {far:,.0f} shares in Q3 2026 (8.6% -> 4.8%)")
debt = 4250 + 1125
eq = 2346
print(f"Committed debt ${debt:,}m vs CapVest equity ${eq:,}m: debt is {debt/(debt+eq)*100:.0f}% of committed funding")
