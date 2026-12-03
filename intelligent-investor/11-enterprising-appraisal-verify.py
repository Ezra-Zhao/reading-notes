#!/usr/bin/env python3
"""Verify the arithmetic claims used in piece 11 (Intelligent Investor ch.10).
All inputs are figures stated in the book chapter itself; this script only
checks the internal arithmetic (sums, ratios, formula outputs)."""

ok = []
def check(name, cond):
    ok.append((name, bool(cond)))
    print(("PASS" if cond else "FAIL"), name)

# Table 24: 1954-1963 fund totals = capital + dividends
check("growth funds 226+44=270", 226 + 44 == 270)
check("S&P composite 203+75=278", 203 + 75 == 278)
check("S&P adjusted 273+45=318", 273 + 45 == 318)
check("growth funds total < S&P total", 270 < 278)

# Table 26 totals: 1959 forecasts vs 1963 actuals (earnings overestimated)
check("earnings forecast 222.45 > actual 179.94", 222.45 > 179.94)
check("earnings overestimate ~23.6%", abs(222.45 / 179.94 - 1 - 0.236) < 0.005)
check("dividend forecast 128.75 > actual 99.99", 128.75 > 99.99)

# Table 25 totals: price forecasts were too low at the same time
check("price forecasts 2697/2830 < actual 3078", 2697 < 3078 and 2830 < 3078)

# Graham growth-stock formula: multiple = 8.5 + 2 * growth%
def mult(g):
    return 8.5 + 2 * g
for g, m in [(0, 8.5), (2.5, 13.5), (5.0, 18.5), (10.0, 28.5), (14.3, 37.1), (20.0, 48.5)]:
    check(f"formula multiple at {g}% = {m}", abs(mult(g) - m) < 0.05)

# Implied growth backed out of a market multiple: g = (M - 8.5) / 2
def implied(m):
    return (m - 8.5) / 2
check("GM multiple 14.1 -> 2.8% implied", abs(implied(14.1) - 2.8) < 0.05)
check("IBM multiple 38.5 -> 15.0% implied", abs(implied(38.5) - 15.0) < 0.05)
check("DJIA multiple 18.6 -> ~5.1% implied", abs(implied(18.6) - 5.1) < 0.1)

# IBM vs International Harvester (1961)
check("IBM 20x EPS 9.10 = 182", abs(20 * 9.10 - 182) < 0.01)
check("IBM investment value 182 is < 1/3 of price 607", 182 < 607 / 3 + 1)
check("Harvester speculative part 55-48=7", 55 - 48 == 7)

# Burton-Dixie: earnings value 1.50*12=18; add half of (NCAV 30 - 18) -> 24
ev = 1.50 * 12
check("Burton-Dixie earnings value = 18", ev == 18)
check("Burton-Dixie adjusted value = 24", ev + (30 - ev) / 2 == 24)

# McCormick buy multipliers form an arithmetic ladder, step 1.5
ladder = [20.0, 18.5, 17.0, 15.5]
check("McCormick ladder step 1.5", all(ladder[i] - ladder[i + 1] == 1.5 for i in range(3)))

# Table 30: five 1957 stocks, all pass P/E<=8 and price < 2/3 NCAV screens
stocks = [  # price, NCAV/share, 1957 EPS, 1959 price
    (11, 18.0, 1.51, 18.0),
    (9, 16.0, 1.48, 16.5),
    (13, 22.5, 1.76, 18.0),
    (22, 41.0, 4.34, 50.0),
    (19, 37.0, 2.45, 36.0),
]
check("all five P/E <= 8", all(p / e <= 8 for p, n, e, _ in stocks))
check("all five price < 2/3 NCAV", all(p < 2 * n / 3 for p, n, e, _ in stocks))
check("1957 total price 74", sum(s[0] for s in stocks) == 74)
check("1959 total 138.5, gain ~87%", abs(sum(s[3] for s in stocks) - 138.5) < 0.01
      and abs(138.5 / 74 - 1 - 0.872) < 0.005)

# Rule 10: appraisal must exceed market price by >= 1/3 -> pay at most 75%
check("1/3 margin rule -> max pay 75% of value", abs(1 / (1 + 1 / 3) - 0.75) < 1e-9)
# Secondary-stock rule: pay at most 67 cents per $1 of appraised value
check("67-cent rule stricter than 75% rule", 0.67 < 0.75)

print()
failed = [n for n, c in ok if not c]
print(f"{len(ok) - len(failed)}/{len(ok)} assertions passed")
raise SystemExit(1 if failed else 0)
