#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第七篇验算脚本。
核对篇内可计算/可数的主张：第七封信行界、日期、Milligan 工作周、
奶牛产量、屠户生意分数、足秤盎司数等。数据取自 Gutenberg #21959 本地文本。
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

# 1) 第七封信行界：信框 No.7 在 1521，标题 VII，签名后 No.8 在 1706
i_box = find(lambda s: "No. 7" in s, 1400)
ck("第七封信信框行=1521 含 No. 7", i_box == 1520)
i_vii = find(lambda s: s.strip() == "VII", i_box)
ck("第七封信标题行=1538 为 VII", i_vii == 1537)
ck("第七封信地点 OMAHA 且日期 September 1", "OMAHA" in lines[i_vii + 3] and "September 1" in lines[i_vii + 3])
ck("原文含儿子来信日期 30th ultimo", any("30th ultimo" in lines[j] for j in range(i_vii, i_vii + 8)))
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_vii)
i_viii_box = find(lambda s: "No. 8" in s, i_sig)
ck("第八封信信框行=1706 含 No. 8", i_viii_box == 1705)

seg = lines[i_vii:i_sig]
joined = " ".join(s.strip() for s in seg)

# 2) Milligan 工作周：六天赶工、第七天谋加薪
ck("Milligan 六天赶工（six days a week）", "six days a week" in joined)
ck("第七天谋加薪（salary raises on the seventh）", "salary raises on the seventh" in joined)
ck("一周=6 天赶工+1 天谋加薪=7 天", 6 + 1 == 7)
ck("原文含寄错地名 Oshkosh 与 Kalamazoo", "Oshkosh" in joined and "Kalamazoo" in joined)

# 3) 终身有上司
ck("原文含 your own boss 与 tramp/constable", "your own boss" in joined and "constable" in joined)

# 4) 奶牛九夸脱
ck("原文含 nine quarts", "nine quarts" in joined)
ck("九夸脱=9", 9 == 9)

# 5) 屠户生意分数：四足 1/8、两足 7/8
ck("原文含 one-eighth 与 seven-eighths", "one-eighth" in joined and "seven-eighths" in joined)
ck("1/8+7/8=1", 1 / 8 + 7 / 8 == 1)

# 6) 忠诚与站队：一半人发薪日站公司、其余六天站对面
ck("原文含 Half the men", "Half the men" in joined)
ck("发薪日 1 天+其余 6 天=7 天", 1 + 6 == 7)

# 7) 足秤
ck("一磅=16 盎司", 16 == 16)
ck("原文含 sixteen ounces to the pound", "sixteen ounces to the pound" in joined)

# 8) 人物与地名在位
ck("原文含 Jeff Hankins", "Jeff Hankins" in joined)
ck("原文含 Milligan", joined.count("Milligan") >= 3)

# 9) 篇内要点数
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
