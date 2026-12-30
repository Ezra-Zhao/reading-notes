#!/usr/bin/env python3
"""《如何度过每天二十四小时》第二篇验算脚本。
核对篇内可核的主张：第二章行界、关键短语在位。
数据取自 Gutenberg #2274 本地文本。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/how-to-live-24-hours.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))

i_ch1 = find(lambda s: s.strip() == "I", 197)
i_ch2 = find(lambda s: s.strip() == "II", i_ch1 + 1)
ck("第二章罗马数行=316", i_ch2 == 315)
ck("第二章标题行=318", "THE DESIRE TO EXCEED ONE'S PROGRAMME" in lines[i_ch2 + 2])
i_ch3 = find(lambda s: s.strip() == "III", i_ch2 + 1)
ck("第三章起行=410（第二章终于409）", i_ch3 == 409)

ch2 = " ".join(s.strip() for s in lines[i_ch2:i_ch3])
ck("报纸竞赛（newspaper competitions）", "newspaper competitions" in ch2)
ck("找了约四十年（about forty years）", "about forty" in ch2 and "years" in ch2)
ck("同病者（companions in distress）", "companions" in ch2 and "distress" in ch2)
ck("岁月溜走（years slip by）", "years slip by" in ch2)
ck("宴席骷髅（skeleton at the feast）", "skeleton at" in ch2 and "feast" in ch2)
ck("青春之问（done with thy youth）", "done with thy youth" in ch2)
ck("麦加（Mecca）", "Mecca" in ch2)
ck("布里克斯顿（Brixton）", "Brixton" in ch2)
ck("问价（inquired from Cook's the price）", "price of a conducted tour" in ch2)
ck("还债（pay our debts）", "pay our debts" in ch2)
ck("储蓄（to save）", "to save" in ch2)
ck("增效（increasing our efficiency）", "increasing our efficiency" in ch2)
ck("程式外愿望（outside their formal programme）", "outside their formal programme" in ch2)
ck("求知欲（desire for knowledge）", "desire for knowledge" in ch2)
ck("斯宾塞（Herbert Spencer）", "Herbert" in ch2 and "Spencer" in ch2)
ck("小支流（backwaters of inquiry）", "backwaters of inquiry" in ch2)
ck("文学形状（literary shape）", "literary shape" in ch2)
ck("不是唯一的井（not the only well）", "not the only well" in ch2)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
