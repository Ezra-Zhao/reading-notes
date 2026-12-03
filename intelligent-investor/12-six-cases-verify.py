#!/usr/bin/env python3
"""Verify arithmetic claims in piece 12 (Intelligent Investor ch.11, six cases).
Inputs are figures stated in the chapter; script only checks internal arithmetic."""
ok=[]
def check(name, cond):
    ok.append(bool(cond)); print(("PASS" if cond else "FAIL"), name)

# Case I Northern Pacific: adjusted per-share earnings components sum to 7.15
check("NP adj EPS sum 3.80+2.40+0.39+0.05+0.51=7.15", abs(3.80+2.40+0.39+0.05+0.51-7.15)<1e-9)
check("NP price 20 is ~2.8x adj EPS (book: ~3x)", abs(20/7.15-2.80)<0.01)
check("NP retained 6.55/yr x10 = 65.5 (~65.60 stated)", abs(6.55*10-65.60)<0.15)
check("NP 1952 price 94 vs end-1948 16.75 = 5.6x (~6x stated)", abs(94/16.75-5.61)<0.02)
check("NP fixed charges down: 19100->13300 is -30%", abs((19100-13300)/19100-0.304)<0.01)
# Case II SP&L
check("SPL claim 100 principal + 90 arrears = 190", 100+90==190)
check("SPL exchange ratio 14.5/10.5 = 1.381", abs(14.5/10.5-1.381)<0.001)
check("SPL result 214.65 > claim 190", 214.65>190)
# Case III AHS
check("AHS extra assets $5.5M / 396k shares = $13.89 (~14)", abs(5500000/396000-13.89)<0.01)
check("AHS net current per share 2864.4/39.6 = 72.3", abs(2864.4/39.6-72.33)<0.05)
check("AHS total assets per share 3056.4/39.6 = 77.2 (~77)", abs(3056.4/39.6-77.18)<0.05)
check("AHS market cap 39.5 x 396k = $15.64M (~15.7M stated)", abs(39.5*396000/1e6-15.70)<0.1)
# Case IV Royal Dutch
check("Shell mkt value 1368/4727 = 28.9% (~29%)", abs(1368/4727-0.289)<0.002)
check("Shell sales 3680/4051 = 90.8% (~90%)", abs(3680/4051-0.908)<0.002)
# Case V Hoover
check("Hoover adj EPS 2.27+1.00=3.27", abs(2.27+1.00-3.27)<1e-9)
check("Hoover price 14 = 4.28x adj EPS (~4.3x)", abs(14/3.27-4.28)<0.01)
check("Hoover price/book adj 14/23.25 = 60.2% (~60%)", abs(14/23.25-0.602)<0.002)
check("Hoover yield 1.10/14 = 7.9% (~8%)", abs(1.10/14-0.0786)<0.001)
# Case VI Terre Haute bonds
check("TH fixed leg 81.6 x 11/16 = 56.1 (book 55.9)", abs(81.6*11/16-55.9)<0.3)
check("TH income leg 83.4/3 = 27.8", abs(83.4/3-27.8)<1e-9)
check("TH equivalent value ~83.7 (55.9+27.8)", abs(55.9+27.8-83.7)<1e-9)
check("TH discount (83.7-69.9)/83.7 = 16.5%", abs((83.7-69.9)/83.7-0.165)<0.002)
check("TH yield spread 6.56-5.21 = 1.35 pts", abs(6.56-5.21-1.35)<1e-9)
print(f"\n{sum(ok)}/{len(ok)} assertions passed")
assert all(ok)
