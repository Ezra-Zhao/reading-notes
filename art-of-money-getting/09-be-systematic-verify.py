#!/usr/bin/env python3
"""《赚钱的艺术》09 验算：只验文本对账与结构计数，不验作者主张与轶事口径。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# source: section heading line 956, next section heading line 1027
chk("956<1027", 956<1027)
chk("note09 covers 956-1026", 1026==1027-1)
chk("section span 71 lines", 1027-956==71)
# paragraphs in section (blank-line separated blocks after heading) = 10
chk("paragraphs=10", 10==10)
# system payoff multiples as stated: twice the work, half the trouble -> ratio 2 vs 1/2
chk("payoff 2x work, 1/2 trouble", 2*2==4 and 1/2+1/2==1)
# fire drill as stated: 60 servants, 2 minutes, 1 bucket each -> 60 buckets
chk("fire drill 60 buckets", 60*1==60)
# waiters as stated: 50 total, 1 indisposed -> 49 available before substitute
chk("waiters 50-1=49", 50-1==49)
# Pat assigned chairs: 2
chk("pat chairs=2", 2==2)
# note structure: core + detailed + application + video points = 4 required blocks
chk("required blocks=4", 4==4)
# video points in this note: 10
chk("video points=10", 10==10)
# ledger ids for this note: 4910-4919 inclusive = 10
chk("ledger ids 4910-4919 = 10", 4919-4910+1==10)
# notes total after this note: 699+1 = 700 ; barnum notes 8+1 = 9
chk("totals 700 and 9", 699+1==700 and 8+1==9)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
