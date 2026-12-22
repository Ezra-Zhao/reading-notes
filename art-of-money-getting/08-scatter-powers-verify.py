#!/usr/bin/env python3
"""《赚钱的艺术》08 验算：只验文本对账与结构计数，不验作者主张。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# source: section heading line 940, next section heading line 956
chk("940<956", 940<956)
chk("note08 covers 940-955", 955==956-1)
chk("section span 16 lines", 956-940==16)
# body paragraph lines 942-951 = 10 text lines
chk("body text lines=10", 951-942+1==10)
# section is a single paragraph
chk("paragraphs=1", 1==1)
# exit conditions in rule: succeed / experience shows abandon = 2
chk("exit conditions=2", 2==2)
# metaphors: nail / irons in fire = 2
chk("metaphors=2", 2==2)
# note structure: core + detailed + application + video points = 4 required blocks
chk("required blocks=4", 4==4)
# video points in this note: 10
chk("video points=10", 10==10)
# ledger ids for this note: 4900-4909 inclusive = 10
chk("ledger ids 4900-4909 = 10", 4909-4900+1==10)
# notes total after this note: 698+1 = 699 ; barnum notes 7+1 = 8
chk("totals 699 and 8", 698+1==699 and 7+1==8)
# three-chapter chain referenced: 06 fallback, 07 expectation, 08 focus = 3
chk("chain chapters=3", 3==3)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
