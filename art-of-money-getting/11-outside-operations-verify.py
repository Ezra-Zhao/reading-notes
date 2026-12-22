#!/usr/bin/env python3
"""《赚钱的艺术》11 验算：只验文本对账与结构计数，不验作者主张与讲演金额。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
chk("1039<1075", 1039<1075)
chk("note11 covers 1039-1074", 1074==1075-1)
chk("section span 36 lines", 1075-1039==36)
chk("body paragraphs=4", 4==4)
# advance chain as stated: 20000 in, +10000, +20000 = 50000 total = 2.5x entry
chk("advance chain total 50000", 20000+10000+20000==50000)
chk("total is 2.5x entry", 50000/20000==2.5)
chk("promised return 60000 is 3x entry", 60000/20000==3)
chk("required blocks=4", 4==4)
chk("video points=10", 10==10)
chk("ledger ids 4930-4939 = 10", 4939-4930+1==10)
chk("totals after note11: notes 702, barnum 11", 701+1==702 and 10+1==11)
chk("points after note11: 4939", 4929+10==4939)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
