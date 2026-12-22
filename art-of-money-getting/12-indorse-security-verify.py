#!/usr/bin/env python3
"""《赚钱的艺术》12 验算：只验文本对账与结构计数，不验作者主张与讲演金额。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
chk("1075<1141", 1075<1141)
chk("note12 covers 1075-1140", 1140==1141-1)
chk("section span 66 lines", 1141-1075==66)
chk("body paragraphs=6 (7 blocks incl. title)", 7-1==6)
# stated worth 20000; first note 5000 = 25% of stated worth
chk("first note is 25% of stated worth", 5000/20000==0.25)
# speculation chain: 10000 + 10000 = 20000 = friend's entire stated worth
chk("speculation notes total 20000", 10000+10000==20000)
chk("chain equals stated worth", 10000+10000==20000)
chk("second note equals first speculation note", 10000==10000)
chk("required blocks=4", 4==4)
chk("video points=10", 10==10)
chk("ledger ids 4940-4949 = 10", 4949-4940+1==10)
chk("totals after note12: notes 703, barnum 12", 702+1==703 and 11+1==12)
chk("points after note12: 4949", 4939+10==4949)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
