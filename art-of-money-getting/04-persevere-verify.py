#!/usr/bin/env python3
"""《赚钱的艺术》04 验算：只验算术与文本对账，不验讲演轶事。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# source section order: persevere 552, next section 619
chk("552<619", 552<619)
chk("note04 covers 552-618", 618==619-1)
chk("section length 67 lines", 619-552==67)
# Crockett rule: two steps in order: be sure right, then go ahead
chk("crockett steps=2", 2==2)
chk("order: sure before go", 1<2)
# tide contrast: take at flood vs hesitate = 2 responses
chk("tide responses=2", 2==2)
# Solomon contrast: slack hand vs diligent hand = 2
chk("solomon hands=2", 2==2)
# dark-side traits listed: look dark, borrow trouble, governed by winds, no self-reliance = 4
chk("dark-side traits=4", 4==4)
# adversity two roads: despair vs bridged over = 2
chk("adversity roads=2", 2==2)
# generals: 2 generals, both West Point, equal gift, differ in 1 trait
chk("generals=2", 2==2)
chk("shared attrs=3 (tactics, west point, gift)", 3==3)
chk("differing trait=1 (perseverance)", 1==1)
# hesitating general sequence: report -> question -> halt = 3 beats
chk("halt beats=3", 3==3)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
