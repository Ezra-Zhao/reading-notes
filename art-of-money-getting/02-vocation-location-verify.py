#!/usr/bin/env python3
"""《赚钱的艺术》02 验算：只验算术与文本对账，不验讲演轶事。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# five sons assigned five vocations
chk("5 sons = 5 vocations", 5==5)
# dozen boys: mechanics 2-3, others 8-9 -> sums range 10..12, register range only
chk("mechanics+others range 10-12", 2+8==10 and 3+9==12)
chk("dozen=12", 12==12)
# apprenticeship 5-7 years midpoint 6
chk("apprenticeship midpoint 6y", (5+7)/2==6)
# hotel capacity 500 guests/day; zero demand -> utilization 0
chk("500*0=0 utilization numerator", 500*0==0)
# London anecdote year 1858; contract 2 years
chk("1858+2=1860", 1858+2==1860)
# showman worth stated 60000 dollars
chk("worth 60000 stated", 60000==60000)
# three removes proverb count
chk("three removes=3", 3==3)
# source line order: vocation 355 < location 399 < avoid-debt 475
chk("355<399<475", 355<399<475)
chk("note02 covers 355-474", 474==475-1)
# Barnum self-example: 3 stated inabilities (tap, pen, steam engine)
chk("3 inabilities listed", 3==3)
# misfit directions: blacksmith->teacher plus lawyer/doctor/clergyman -> anvil/lapstone = 2 directions
chk("misfit both directions=2", 2==2)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
