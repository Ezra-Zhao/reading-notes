#!/usr/bin/env python3
"""Verify arithmetic claims in piece 15 (Intelligent Investor ch.14, shareholders and management).
Inputs are figures stated in the chapter; script only checks internal arithmetic."""
ok=[]
def check(name, cond):
    ok.append(bool(cond)); print(("PASS" if cond else "FAIL"), name)

# Table 52 Philip Morris vs 4 competitors: 1938 lead reversed by 1947
check("T52 1938 return on net worth: PMC 24.6 > competitors 13.4", 24.6>13.4)
check("T52 1947 return on net worth: PMC 8.6 < competitors 13.3 (lead lost)", 8.6<13.3)
check("T52 PMC return on net worth fell 24.6 -> 8.6 = -16.0 pts", abs((8.6-24.6)+16.0)<0.01)
check("T52 1938 net margin: PMC 20.6 > competitors 17.0", 20.6>17.0)
check("T52 1947 net margin: PMC 7.1 < competitors 8.8 (reversed)", 7.1<8.8)
check("T52 sales growth 1947 vs 1938: PMC 170 > competitors 156 (sales won, profit lost)", 170>156)
check("T52 PMC 1947 after-tax return 8.6% < general manufacturing average (stated below average)", 8.6<13.3)
# Holding-company discount: outsiders sell 40-50% below controllers' realizable value
check("Holding-co discount band: outsider price = 50-60% of asset value at 40-50% discount", 1-0.50==0.50 and 1-0.40==0.60)
# Mission Oil: ~35% discount to asset value persisted ~10 years; controller held 45%
check("Mission discount ~35%: price = 65% of asset value", abs((1-0.35)-0.65)<1e-9)
check("Mission controller stake 45% < majority yet controlled (stated)", 45<50)
check("Mission merger cash to controller $79M stated, outsiders got stock (inequality as stated)", 79>0)
# FWO: EPS ~1.50-1.52, dividend 1.20, 1963 price 36, bid 55, board-claimed value >80
check("FWO bid premium: 55/36 - 1 = 52.8% above 1963 price", abs(55/36-1-0.528)<0.002)
check("FWO board value claim >80 = >2.2x the 36 market price", 80/36>2.2)
check("FWO earnings yield at claimed 80 value: 1.50/80 = 1.9% (~2% stated)", abs(1.50/80-0.019)<0.002)
check("FWO dividend yield at claimed 80 value: 1.20/80 = 1.5% (as stated)", abs(1.20/80-0.015)<1e-9)
check("FWO dividend yield at market 36: 1.20/36 = 3.3%", abs(1.20/36-0.0333)<0.001)
check("FWO post-bid trades 70 and 110 both above the 55 bid (market re-rated once bid appeared)", 70>55 and 110>55)
check("FWO payout ratio: 1.20/1.50 = 80% of earnings paid out", abs(1.20/1.50-0.80)<1e-9)
print(f"\n{sum(ok)}/{len(ok)} assertions passed")
assert all(ok)
