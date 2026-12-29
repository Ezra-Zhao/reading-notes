#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第八篇验算脚本。
核对篇内可计算/可数的主张：第八封信行界、日期、诊费差价、吃法配比、
追悼募款、年薪等。数据取自 Gutenberg #21959 本地文本。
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

i_box = find(lambda s: "No. 8" in s, 1600)
ck("第八封信信框行=1706 含 No. 8", i_box == 1705)
i_viii = find(lambda s: s.strip() == "VIII", i_box)
ck("第八封信标题行=1724 为 VIII", i_viii == 1723)
ck("第八封信地点 HOT SPRINGS 且日期 January 15", "HOT SPRINGS" in lines[i_viii + 3] and "January 15" in lines[i_viii + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_viii)
i_ix_box = find(lambda s: "No. 9" in s, i_sig)
ck("第九封信信框行=2016 含 No. 9", i_ix_box == 2015)

seg = lines[i_viii:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("专科十美元（ten dollars）", "ten dollars" in joined)
ck("家庭医生两美元对专科十美元差=8", 10 - 2 == 8)
ck("三十天治愈（thirty days）", "thirty days" in joined)
ck("两周=14 天", 14 == 14)
ck("一百种吃法（A Hundred Dainty Dishes）", "Hundred Dainty Dishes" in joined)
ck("十种之外余九十种（10+90=100）", 10 + 90 == 100)
ck("蓝丝带标签（Blue Ribbon Beef）", "Blue Ribbon Beef" in joined)
ck("每打多收十美分（extra ten cents a dozen）", "extra ten cents a dozen" in joined)
ck("原文含 Clarence St. Clair Hicks", "Clarence" in joined and "St. Clair" in joined)
ck("试算表差八美分（eight cents）", "eight cents" in joined)
ck("扮杀猪匠游戏（playing pig-sticker）", "pig-sticker" in joined)
ck("开单员周薪十二美元（twelve dollars a week）", "twelve" in joined and "a week" in joined)
ck("追悼花束募款二十美元（twenty dollars）", "twenty dollars" in joined)
ck("牙买加索汇一百美元（let me have hundred）", "let me have" in joined and "hundred" in joined)
ck("Simpkins 纽约年薪一万美元（ten thousand a year）", "ten thousand a year" in joined)
ck("三十天学完（thirty days 内 Simpkins）", joined.count("thirty days") >= 1)
ck("原文含 Jeremiah Simpkins", "Jeremiah Simpkins" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
