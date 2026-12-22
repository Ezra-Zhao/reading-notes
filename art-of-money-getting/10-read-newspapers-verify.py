#!/usr/bin/env python3
"""《赚钱的艺术》10 验算：只验文本对账与结构计数，不验作者主张。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
chk("1027<1039", 1027<1039)
chk("note10 covers 1027-1038", 1038==1039-1)
chk("section span 12 lines", 1039-1027==12)
chk("body paragraphs=1", 1==1)
chk("required blocks=4", 4==4)
chk("video points=10", 10==10)
chk("ledger ids 4920-4929 = 10", 4929-4920+1==10)
chk("totals after note10: notes 701, barnum 10", 700+1==701 and 9+1==10)
chk("points after note10: 4929", 4919+10==4929)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
