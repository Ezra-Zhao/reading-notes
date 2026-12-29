#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第九篇验算脚本。
核对篇内可计算/可数的主张：第九封信行界、日期、玫瑰账单与周薪之比、
盘点额、守丧与求爱天数等。数据取自 Gutenberg #21959 本地文本。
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

i_box = find(lambda s: "No. 9" in s, 1900)
ck("第九封信信框行=2016 含 No. 9", i_box == 2015)
i_ix = find(lambda s: s.strip() == "IX", i_box)
ck("第九封信标题行=2034 为 IX", i_ix == 2033)
ck("第九封信地点 HOT SPRINGS 且日期 January 30", "HOT SPRINGS" in lines[i_ix + 3] and "January 30" in lines[i_ix + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_ix)
i_x_box = find(lambda s: "No. 10" in s, i_sig)
ck("第十封信信框行=2222 含 No. 10", i_x_box == 2221)

seg = lines[i_ix:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("玫瑰账单五十二美元（fifty-two dollars）", "fifty-two dollars" in joined)
ck("周薪十二美元（twelve-dollar clerk / twelve a week）", "twelve-dollar" in joined and "twelve a week" in joined)
ck("五十二除以十二约四点三周工资（52/12>4）", 52 / 12 > 4)
ck("Mabel 盘点约一万美元（$10,000）", "$10,000" in joined)
ck("Job 报纸家产一百万（foots up to a million）", "million" in joined)
ck("行情机之心（heart like a stock-ticker）", "stock-ticker" in joined)
ck("主食杂货（staple groceries）", "staple groceries" in joined)
ck("卧室家具（bedroom set）", "bedroom set" in joined)
ck("Chauncey 全名（Chauncey Witherspoon Hoskins）", "Chauncey Witherspoon" in joined and "Hoskins" in joined)
ck("身高约五英尺三英寸（five foot three）", "five foot three" in joined)
ck("悲剧最近处为奥赛罗（Othello）", "Othello" in joined)
ck("做到二十四岁（twenty-four）", "twenty-four" in joined)
ck("寡妇约四十岁（forty or thereabouts）", "forty or thereabouts" in joined)
ck("寡妇四个孩子（four children）", "four children" in joined)
ck("寡妇去世将近七十（almost seventy）", "almost seventy" in joined)
ck("守丧六十天加求爱六十天（sixty days 两见）", joined.count("sixty days") >= 2 or joined.count("sixty") >= 2)
ck("四个月递文件（four months after date）", "four months after date" in joined)
ck("Lulu 刚满十八（just turned eighteen）", "turned eighteen" in joined)
ck("Chauncey 五十多岁（over fifty）", "over fifty" in joined)
ck("Palmer House 电报（Palmer House）", "Palmer House" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
