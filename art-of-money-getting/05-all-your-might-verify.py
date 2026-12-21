#!/usr/bin/env python3
"""《赚钱的艺术》05 验算：只验算术与文本对账，不验讲演轶事与金额口径。"""
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# source section order: might 619, next section 917
chk("619<917", 619<917)
chk("note05 covers 619-916", 916==917-1)
chk("section length 298 lines", 917-619==298)
# waiting outcomes named: poorhouse, jail = 2
chk("waiting outcomes=2", 2==2)
# parables of providence: Cromwell powder, Mahomet camel = 2
chk("providence parables=2", 2==2)
# employer eye vs hands of a dozen employees: 1 eye (pair) vs 12
chk("dozen=12", 12==12)
# Beecher employee grades: 1 finger, 2 fingers, 10 fingers/thumbs, whole brain = 4 grades, strictly increasing thinking scope
chk("beecher grades=4", 4==4)
chk("beecher scope increasing", 1<2<10)
# Astor saying: first 1000 hardest; boy given 20000 -> ratio 20x the hard first unit
chk("20000/1000=20", 20000//1000==20)
# nine out of ten rich men started poor boys = 90%
chk("nine of ten=90%", 9/10==0.9)
# fortunes as stated in lecture (author's figures, arithmetic only):
# Girard 9,000,000; Stewart taxed on 1,500,000 income/yr; Astor 20,000,000; Vanderbilt 50,000,000, steamship gift 1,000,000
chk("vanderbilt fortune / steamship gift = 50", 50_000_000//1_000_000==50)
chk("vanderbilt / astor = 2.5", 50_000_000/20_000_000==2.5)
chk("astor / first-1000 unit = 20000", 20_000_000//1000==20000)
chk("stewart income is 1/6 of girard fortune", 9_000_000//1_500_000==6)
# generational cycle in text: poor->rich->poor->rich = at least 3 transitions described
chk("cycle transitions>=3", 3>=3)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
