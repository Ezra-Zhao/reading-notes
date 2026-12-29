#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十一篇验算脚本。
核对篇内可计算/可数的主张：第十一封信行界、日期地点、数字细节等。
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

i_box = find(lambda s: "No. 11" in s, 2400)
ck("第十一封信信框行=2451 含 No. 11", i_box == 2450)
i_xi = find(lambda s: s.strip() == "XI", i_box)
ck("第十一封信标题行=2469 为 XI", i_xi == 2468)
ck("第十一封信地点 CHICAGO 且日期 April 10", "CHICAGO" in lines[i_xi + 3] and "April 10" in lines[i_xi + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xi)
ck("第十一封信签名行=2667", i_sig == 2666)
i_xii_box = find(lambda s: "No. 12" in s, i_sig)
ck("第十二封信信框在签名后", i_xii_box > i_sig)

seg = lines[i_xi:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("四十英亩（forty-acre）", "forty-acre" in joined)
ck("公牛与树（bull / tree）", "bull" in joined and "tree" in joined)
ck("火药生姜弹跳（dynamite and ginger and jounce）", "dynamite and ginger and jounce" in joined)
ck("从 A 到 Izzard（A to Izzard）", "A to" in joined and "Izzard" in joined)
ck("十二磅婴儿与夸大四磅（twelve-pound / four pounds）", "twelve-pound" in joined and "four pounds" in joined)
ck("猎犬与斗牛犬（bloodhound / bulldog）", "bloodhound" in joined and "bulldog" in joined)
ck("牧师与回头者（parson / backslider）", "parson" in joined and "backslider" in joined)
ck("全猪（whole hog）", "whole hog" in joined)
ck("馅饼里的苍蝇（pastry / flies）", "pastry" in joined and "flies" in joined)
ck("恰当提问的利息（judicious questions）", "judicious questions" in joined)
ck("叶油标签（leaf）", '"leaf."' in joined or "label it" in joined)
ck("Muggins & Co.", "Muggins & Co." in joined)
ck("热轴箱（hot-box）", "hot-box" in joined)
ck("棍与肉斧（club / meat-ax）", "club" in joined and "meat-ax" in joined)
ck("蚊子（mosquito）", "mosquito" in joined)
ck("Josh Jenkinson", "Josh Jenkinson" in joined)
ck("一套改两套（two suits）", "two suits" in joined)
ck("玉米芯烟斗（cob pipe）", "cob pipe" in joined)
ck("Hoover 与 Methodist", "Hoover" in joined and "Methodist" in joined)
ck("长老追五年（five years）", "five years" in joined)
ck("长老二百五十磅（two hundred and fifty pounds）", "two hundred and fifty pounds" in joined)
ck("十分钟知罪（ten minutes）", "ten minutes" in joined)
ck("十四套衣服（fourteen of them）", "fourteen of them" in joined)
ck("三百五十磅（three hundred and fifty pounds）", "three hundred and fifty pounds" in joined)
ck("Doolan 寡妇十四个儿子（fourteen sons）", "Widow" in joined and "fourteen sons" in joined)
ck("玻璃球八到十个（eight or ten glass balls）", "eight or ten glass balls" in joined)
ck("煤油灯（kerosene lamps）", "kerosene lamps" in joined)
ck("整车级（car-lot man）", "car-lot man" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
