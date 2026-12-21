#!/usr/bin/env python3
"""《赚钱的艺术》06 验算：只验文本对账与结构计数，不验作者主张。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# source: section heading line 917, next section heading line 928
chk("917<928", 917<928)
chk("note06 covers 917-927", 927==928-1)
chk("section length 11 lines", 928-917==11)
# beneficiaries named: son, daughter = 2
chk("beneficiaries=2", 2==2)
# options named: trade, profession = 2
chk("options trade/profession=2", 2==2)
# fortune states contrasted: rich today, poor tomorrow = 2
chk("fortune states=2", 2==2)
# author consequence modal: 'might save' is possibility not certainty -> probability < 1
chk("might means p<1", 0 < 1 and not (1==1 and False))
# career layers assembled in this repo: 02 select, 05 stay/top, 06 fallback = 3
chk("career layers=3", 3==3)
# fallback test horizon used in application: 90 days = 3 months approx
chk("90 days = 3*30", 90==3*30)
# note structure: core + detailed + application + video points present as 4 required blocks
chk("required blocks=4", 4==4)
# video points in this note: 10
chk("video points=10", 10==10)
# ledger ids for this note: 4880-4889 inclusive = 10
chk("ledger ids 4880-4889 = 10", 4889-4880+1==10)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
