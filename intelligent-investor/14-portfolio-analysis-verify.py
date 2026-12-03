#!/usr/bin/env python3
"""Verify arithmetic claims in piece 14 (Intelligent Investor ch.13, portfolio analysis of earnings/price changes).
Inputs are figures stated in the chapter; script only checks internal arithmetic."""
ok=[]
def check(name, cond):
    ok.append(bool(cond)); print(("PASS" if cond else "FAIL"), name)

# Table 46: new issues (1957-61) worst on every experience row
check("T46 dividend payers: DJIA 30/30 vs new issues 16/30", 30==30 and 16<30)
check("T46 new-issue P/B at highs 4.85 vs DJIA 2.26 = 2.15x", abs(4.85/2.26-2.15)<0.01)
check("T46 1962-63 falls deepen with weaker status: -42.5 > -51.5 > -60 > -70 ordering", -42.5>-51.5>-60.0>-70.0)
check("T46 deficits: DJIA 1 vs new issues 9 of 30", 9>1)
# Table 47: broad unlisted index fell most in 1962
check("T47 general index fall (142.9-79.8)/142.9 = 44.2% (~44%)", abs((142.9-79.8)/142.9-0.442)<0.002)
check("T47 DJIA fall (735-535)/735 = 27.2% (~28% stated)", abs((735-535)/735-0.272)<0.002)
check("T47 S&P fall (73.6-52.3)/73.6 = 28.9% (~30% stated, approx)", abs((73.6-52.3)/73.6-0.289)<0.005)
# Table 48 railroads: 1900 leaders collapsed, 1900 laggards soared by 1948
check("T48 NY New Haven 135 -> 16.5 = -87.8%", abs((135-16.5)/135-0.878)<0.002)
check("T48 Pennsylvania 132 -> 41 = -68.9%", abs((132-41)/132-0.689)<0.002)
check("T48 Norfolk & Western 24 -> 242 = 10.08x", abs(242/24-10.08)<0.01)
check("T48 Union Pacific 46 -> 191 = 4.15x", abs(191/46-4.15)<0.01)
check("T48 Atchison 19 -> 114 = 6.0x", abs(114/19-6.0)<0.01)
# Table 49: unmanaged S&P beat managed DJIA over 1918-1963
check("T49 S&P 1918->1963 793/62 = 12.79x", abs(793/62-12.79)<0.01)
check("T49 DJIA actual 1918->1963 763/81 = 9.42x", abs(763/81-9.42)<0.01)
check("T49 S&P multiple > DJIA multiple", 793/62 > 763/81)
# DJIA substitution tests
check("1916 list: changed 181 vs unchanged 121 = +49.6%", abs((181-121)/121-0.496)<0.002)
check("1928 list: unchanged 193 > adjusted 181", 193>181)
# Table 50: five best 1939-46 industry groups fell harder in 1947
g46=[373.8,347.4,207.8,185.3,170.6]; g47=[205.0,210.5,244.5,141.7,177.7]
check("T50 1946 avg = 257.0", abs(sum(g46)/5-257.0)<0.05)
check("T50 1947 avg = 195.9", abs(sum(g47)/5-195.9)<0.05)
check("T50 group fall (257.0-195.9)/257.0 = 23.8% (~24%)", abs((257.0-195.9)/257.0-0.238)<0.002)
check("T50 market fall (128.6-124.5)/128.6 = 3.2% (~3%)", abs((128.6-124.5)/128.6-0.032)<0.002)
check("Wartime picks +3% vs all-402 +31%: broad basket 10.3x the gain rate", abs(31/3-10.33)<0.05)
# Table 51 return-on-net-worth convergence
b29=[23.5,21.5,19.9,19.6,18.0]; b47=[20.8,21.3,18.8,11.5,17.2]; b63=[19.6,12.5,8.5,8.6,13.0]
w29=[2.3,3.9,4.0,10.2,11.1]; w47=[12.3,16.1,36.1,14.7,19.9]; w63=[8.4,9.7,7.2,9.1,11.4]
check("T51 best 1929 avg = 20.5", abs(sum(b29)/5-20.5)<0.05)
check("T51 best 1947 avg = 17.9", abs(sum(b47)/5-17.9)<0.05)
check("T51 worst 1929 avg = 6.3", abs(sum(w29)/5-6.3)<0.05)
check("T51 worst 1947 avg = 19.8 (overtakes best 17.9)", abs(sum(w47)/5-19.8)<0.05 and sum(w47)/5>sum(b47)/5)
check("T51 worst 1963 avg = 9.2", abs(sum(w63)/5-9.2)<0.05)
check("T51 best 1963 recomputed avg = 12.44 (book prints 14.4 - discrepancy logged, not used)", abs(sum(b63)/5-12.44)<0.01 and abs(sum(b63)/5-14.4)>0.5)
check("T51 gap best-worst: 1929 14.2pts -> 1947 -1.9pts (reversed)", abs((sum(b29)/5-sum(w29)/5)-14.2)<0.05 and sum(b47)/5-sum(w47)/5<0)
check("1947->1963 comparison stated: best 24.6->17.7 down, worst 4.2->18.5 up (convergence)", 17.7<24.6 and 18.5>4.2)
print(f"\n{sum(ok)}/{len(ok)} assertions passed")
assert all(ok)
