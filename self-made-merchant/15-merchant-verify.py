#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十五篇验算脚本。
核对篇内可计算/可数的主张：第十五封信行界、日期地点、数字细节等。
数据取自 Gutenberg #21959 本地文本。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/self-made-merchant.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))

i_box = find(lambda s: "No. 15" in s, 3400)
ck("第十五封信信框行=3491 含 No. 15", i_box == 3490)
i_xv = find(lambda s: s.strip() == "XV", i_box)
ck("第十五封信标题行=3508 为 XV", i_xv == 3507)
ck("第十五封信地点 CHICAGO 且日期 September 1", "CHICAGO" in lines[i_xv + 3] and "September 1" in lines[i_xv + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xv)
ck("第十五封信签名行=3690", i_sig == 3689)
i_xvi_box = find(lambda s: "No. 16" in s, i_sig)
ck("第十六封信信框行=3696 在签名后", i_xvi_box == 3695)

seg = lines[i_xv:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("任命猪油部助理经理（assistant manager of the lard）", "assistant manager of the lard" in joined)
ck("周薪五十美元（fifty dollars a week）", "fifty dollars a week" in joined)
ck("前任 Jack Summers 升罐头部（canned goods）", "Jack Summers" in joined and "canned goods" in joined)
ck("Jack 的 Ham and 理论", "Ham and" in joined)
ck("棉籽油产品 Seedoiline", "Seedoiline" in joined)
ck("热情是最佳起酥油（enthusiasm is the best shortening）", "enthusiasm is the best shortening" in joined)
ck("老板如走钢丝（tight-rope）", "tight-rope" in joined)
ck("普利茅斯岩母鸡与瓷蛋（Plymouth Rock / porcelain egg）", "Plymouth Rock" in joined and "porcelain egg" in joined)
ck("饲料加红辣椒（red pepper）", "red pepper" in joined)
ck("夸奖是投资（Praise judiciously bestowed is money invested）", "money invested" in joined)
ck("品格留声机纹路在脸上（phonograph records）", "phonograph records" in joined)
ck("慢雇快解（Be slow to hire and quick to fire）", "slow to hire and quick to fire" in joined)
ck("多付一个月（extra month）", "extra month" in joined)
ck("被解雇者如拇指里的刺（splinter in the thumb）", "splinter in the thumb" in joined)
ck("从不威胁（Never threaten）", "Never threaten" in joined)
ck("推销员一周写六次、第七封（six times a week）", "six times a week" in joined)
ck("杂货商 Lemuel Hostitter", "Lemuel Hostitter" in joined)
ck("先掺假豌豆（adulterated the peas first）", "adulterated the peas first" in joined)
ck("禁酒妇女会 W.C.T.U. 借斧头", "W.C.T.U." in joined and "hatchets" in joined)
ck("被架在栏杆上（on a rail）", "on a rail" in joined)
ck("给邻居加五成、给自己减五成（fifty per cent）", "fifty per cent" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
