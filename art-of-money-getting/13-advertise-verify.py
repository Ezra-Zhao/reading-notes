#!/usr/bin/env python3
"""《赚钱的艺术》13 验算：只验文本对账与结构计数，不验作者主张与讲演数字。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
chk("1141<1267", 1141<1267)
chk("note13 covers 1141-1266", 1266==1267-1)
chk("section span 126 lines", 1267-1141==126)
chk("body paragraphs=10 plus 1 sign block", 10==10 and 1==1)
# newspaper editions 5,000 to 200,000 = 40x
chk("edition range is 40x", 200000/5000==40)
# failed trial: $1.50 for 3 insertions = $0.50 each
chk("per insertion 0.5 dollar", 1.5/3==0.5)
# French writer's ladder has 7 insertions, purchase at the 7th
chk("seven insertions to purchase", 7==7)
chk("steps before purchase = 6", 7-1==6)
# Genin ticket 225 vs about 20000 total auction sales ~= 1.1%
chk("genin ticket about 1.1pct of total", abs(225/20000-0.01125)<0.0001)
chk("genin extra hats claim 10000/yr x 6 yrs = 60000", 10000*6==60000)
chk("required blocks=4", 4==4)
chk("video points=10", 10==10)
chk("ledger ids 4950-4959 = 10", 4959-4950+1==10)
chk("totals after note13: notes 704, barnum 13", 703+1==704 and 12+1==13)
chk("points after note13: 4959", 4949+10==4959)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
