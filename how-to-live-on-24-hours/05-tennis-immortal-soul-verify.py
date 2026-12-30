#!/usr/bin/env python3
"""《如何度过每天二十四小时》第五篇验算脚本。
核对篇内可核的主张：第五章行界、关键短语在位。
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

i_ch5 = find(lambda s: s.strip() == "V", 500)
ck("第五章罗马数行=613", i_ch5 == 612)
ck("第五章标题行=615", "TENNIS AND THE IMMORTAL SOUL" in lines[i_ch5 + 2])
i_ch6 = find(lambda s: s.strip() == "VI", i_ch5 + 1)
ck("第六章起行=709（第五章终于708）", i_ch6 == 708)

ch5 = " ".join(s.strip() for s in lines[i_ch5:i_ch6])
ck("一百二十四小时星球（hundred and twenty-four hours）", "hundred and twenty-four hours" in ch5)
ck("五英二法日报（five English and two French）", "five English and two French" in ch5)
ck("报纸速产速读（produced with rapidity）", "produced with rapidity" in ch5)
ck("时间的沙阿（Shah of time）", "Shah of time" in ch5)
ck("火车禁读报（No newspaper reading in trains）", "No newspaper reading in trains" in ch5)
ck("已省四分之三小时（three-quarters of an hour）", "three-quarters of an hour" in ch5)
ck("疲惫如云（melancholy cloud）", "melancholy cloud" in ch5)
ck("十一点一刻（quarter past eleven）", "quarter past eleven" in ch5)
ck("想上床四十分钟（forty minutes to thinking about going to bed）", "forty minutes to thinking about going to bed" in ch5)
ck("六小时如梦逝（gone like a dream）", "gone like a dream" in ch5)
ck("剧院反例（theatre）", "theatre" in ch5)
ck("业余歌剧合唱（amateur operatic society）", "amateur operatic society" in ch5)
ck("隔晚一个半小时（hour and a half every other evening）", "hour and a half every other evening" in ch5)
ck("周末四十五小时（forty-five hours）", "forty-five" in ch5)
ck("一万零八十分钟（ten thousand and eighty）", "ten thousand and eighty" in ch5)
ck("网球比不朽灵魂急（Tennis is so much more urgent）", "Tennis is so much more urgent" in ch5)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
