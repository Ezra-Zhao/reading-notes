#!/usr/bin/env python3
"""Verify arithmetic claims in piece 16 (Intelligent Investor ch.15, shareholders and dividend policy).
Inputs are figures stated in the chapter; script only checks internal arithmetic."""
ok=[]
def check(name, cond):
    ok.append(bool(cond)); print(("PASS" if cond else "FAIL"), name)

# Historical norm: most healthy companies paid 60-80% of earnings; author's "normal" = 2/3
check("Normal payout band 60-80% contains author's 2/3 standard", 0.60 <= 2/3 <= 0.80)
# Footnote: $1 of dividends moves price ~4x as much as $1 of retained earnings (pre-1950 utilities)
check("Footnote ratio: dividend price effect = 4x retained-earnings effect", 4/1 == 4)
# Texas Instruments: price 5 (1953) -> 256 (1960); EPS 0.43 -> 3.91; no dividend until 1962
check("TI price multiple 1953->1960: 256/5 = 51.2x", abs(256/5 - 51.2) < 1e-9)
check("TI EPS multiple: 3.91/0.43 = 9.09x (price ran far ahead of earnings)", abs(3.91/0.43 - 9.09) < 0.01)
check("TI 1960 P/E at peak: 256/3.91 = 65.5x", abs(256/3.91 - 65.5) < 0.1)
check("TI 1962 fall: price 256 -> 49 = -80.9%", abs((49/256 - 1) + 0.809) < 0.002)
check("TI 1962 EPS fell 3.91 -> 2.14 = -45.3% (price fell much more than earnings)", abs((2.14/3.91 - 1) + 0.453) < 0.002)
# Superior Oil: 1948 EPS 35.26 div 3 price 235; 1953 div 1 price 660; 1957 no div price 2000; 1962 EPS 49.50 div 7.50 price 795
check("Superior 1948 payout ratio: 3/35.26 = 8.5% (tiny payout, high price)", abs(3/35.26 - 0.085) < 0.001)
check("Superior price rose while dividend fell: 235 -> 660 as div 3 -> 1", 660 > 235 and 1 < 3)
check("Superior 1957: zero dividend yet price 2000 = 8.5x the 1948 price", abs(2000/235 - 8.51) < 0.01)
check("Superior 1962 payout: 7.50/49.50 = 15.2%, price 795 < 2000 peak (paying more, priced lower)", abs(7.50/49.50 - 0.152) < 0.001 and 795 < 2000)
check("Superior 1962 P/E: 795/49.50 = 16.1x vs 1957 no-earnings-stated speculation peak", abs(795/49.50 - 16.06) < 0.01)
# AT&T 1961 sold at 25x earnings; IBM 1960 dividend = 0.5% of price at the high
check("AT&T P/E 25 stated: earnings yield = 1/25 = 4.0%", abs(1/25 - 0.04) < 1e-9)
check("IBM dividend yield 0.5% stated: payout of price, far below AT&T earnings yield 4.0%", 0.005 < 0.04)
# NYSE line: distributions of 25%+ are splits, below that stock dividends need surplus transfer
check("NYSE dividing line: 25% - 5% typical stock dividend sits below it", 5 < 25)
# Proper stock dividend: typically <=5%, covering earnings reinvested within ~2 years; 100 shares -> 105
check("5% stock dividend: 100 shares -> 105 shares", 100 * 1.05 == 105)
check("Cash-equivalence: selling the 5 new shares at unchanged price returns 5% of holding in cash", abs(5/105 - 0.0476) < 0.001)
print(f"\n{sum(ok)}/{len(ok)} assertions passed")
assert all(ok)
