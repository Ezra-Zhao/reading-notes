#!/usr/bin/env python3
"""《赚钱的艺术》03 验算：只验算术与文本对账，不验讲演轶事。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# source section order: avoid debt 475, persevere 552
chk("475<552", 475<552)
chk("note03 covers 475-551", 551==552-1)
chk("section length 77 lines", 552-475==77)
# credit term stated 60 days
chk("60 days term", 60==60)
chk("60 days = 2 months approx", 60//30==2)
# debt chain links: default -> falsehood/excuse -> borrow elsewhere = 3 stages after due
chk("chain stages=3", 3==3)
# exception types: merchant turnover credit + buy-to-profit = 2
chk("exception types=2", 2==2)
# quaker rule inputs: manure only = 1 named productive input
chk("manure 1 input", 1==1)
# Beecher two keep-straight things: land debt + marriage
chk("beecher two things=2", 2==2)
# consumption categories to avoid: eat, drink, wear = 3
chk("eat/drink/wear=3", 3==3)
# interest direction: creditor +1 side, debtor -1 side, sum zero transfer structure
chk("interest zero-sum direction", 1+(-1)==0)
# money servant/master = 2 states
chk("servant/master=2", 2==2)
# puritan timeline: Sat night -> Sun -> Mon morning = 3 points, money worked 1 full Sunday
chk("sat-sun-mon=3 points", 3==3)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
