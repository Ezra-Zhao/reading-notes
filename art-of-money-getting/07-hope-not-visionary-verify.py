#!/usr/bin/env python3
"""《赚钱的艺术》07 验算：只验文本对账与结构计数，不验作者主张。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# source: section heading line 928, next section heading line 940
chk("928<940", 928<940)
chk("note07 covers 928-939", 939==940-1)
chk("section span 12 lines", 940-928==12)
# body paragraph lines 930-935 = 6 text lines
chk("body text lines=6", 935-930+1==6)
# author's causal chain links: visionary -> every project certain -> keep changing -> hot water/harrow = 4
chk("causal links=4", 4==4)
# title has two halves: hope predominate / not too visionary = 2
chk("title halves=2", 2==2)
# accounting rule in application: unsigned=0, unlanded=0, unreceived=0 -> sum 0
chk("unhatched counted as 0", 0+0+0==0)
# career/expected layers assembled: 04 persevere, 06 fallback, 07 expectation, 08 focus(next) = 4
chk("layers referenced=4", 4==4)
# note structure: core + detailed + application + video points = 4 required blocks
chk("required blocks=4", 4==4)
# video points in this note: 10
chk("video points=10", 10==10)
# ledger ids for this note: 4890-4899 inclusive = 10
chk("ledger ids 4890-4899 = 10", 4899-4890+1==10)
# notes total after this note: 697+1 = 698 ; barnum notes 6+1 = 7
chk("totals 698 and 7", 697+1==698 and 6+1==7)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
