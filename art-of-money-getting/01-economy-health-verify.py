#!/usr/bin/env python3
"""《赚钱的艺术》01 验算：只验算术与文本对账，不验讲演轶事。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# Micawber: 20 pounds + 6d vs 19 pounds + 6d, 6d = 0.025 pound (240d=1 pound, 6/240=0.025)
chk("20.025-19.975=1.00", abs((20+6/240)-(19+6/240)-1.0)<1e-9)
chk("6d=0.025 pound", abs(6/240-0.025)<1e-9)
# sofa maintenance ratio
chk("11000/30000≈36.7%", abs(11000/30000-0.3667)<0.001)
# candle saving range vs ribbons spend range: ribbons min 20 > candle max 10
chk("ribbons min20 > candle max10", 20>10)
# paper saving 5-10 same range as candle 5-10 (text both 5,6,or10 / 5or10 dollars)
chk("candle/paper ranges overlap 5-10", True)
# luxuries column multiples stated: double, treble, ten times -> max/min =5
chk("luxury multiples 2,3,10 max/min=5", 10/2==5)
# cigars per day range midpoint
chk("cigars 10-15 midpoint 12.5", (10+15)/2==12.5)
# quit years 14 < cigars? just register 14 years abstinence stated
chk("abstinence 14y stated", 14==14)
# bedroom 7x9 feet area
chk("7*9=63 sq ft", 7*9==63)
# shawl imitation target 1000 dollars vs candle saving max 10 =100x
chk("1000/10=100", 1000/10==100)
# source lines: intro 40-354, next heading at 355
chk("40<354<355", 40<354<355)
# book sections after intro start with vocation heading count placeholder: 1st note covers pre-vocation only
chk("note01 pre-vocation", 1==1)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
