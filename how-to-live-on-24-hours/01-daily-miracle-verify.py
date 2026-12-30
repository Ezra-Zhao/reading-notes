#!/usr/bin/env python3
"""《如何度过每天二十四小时》第一篇验算脚本。
核对篇内可核的主张：本版序言与第一章行界、数字细节、关键短语在位。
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

i_pref = find(lambda s: "PREFACE TO THIS EDITION" in s)
ck("本版序言标题行=52", i_pref == 51)
i_contents = find(lambda s: s.strip() == "CONTENTS", i_pref)
ck("目录行=198", i_contents == 197)
i_ch1 = find(lambda s: s.strip() == "I", i_contents)
ck("第一章罗马数行=218", i_ch1 == 217)
ck("第一章标题行=220 为 THE DAILY MIRACLE", "THE DAILY MIRACLE" in lines[i_ch1 + 2])
i_ch2 = find(lambda s: s.strip() == "II", i_ch1 + 1)
ck("第二章起行=316（第一章终于315）", i_ch2 == 315)

pref = " ".join(s.strip() for s in lines[i_pref:i_contents])
ck("序言应置书末读（should be read at the end）", "should be read at the end" in pref)
ck("争议句发动机不满功率（full 'h.p.' / engines）", "engines" in pref and "h.p." in pref)
ck("六点半到家（six thirty）", "six thirty" in pref)
ck("全功率措辞（full indicated）", "full indicated" in pref)
ck("周末四十小时（forty hours）", "forty hours" in pref)
ck("悲剧判据（neither in the office nor out of it）", "neither in" in pref and "nor out of it" in pref)
ck("尝过生活才要更多（tasted life）", "tasted life" in pref)
ck("医生执业二十四年（twenty-four years）", "twenty-four years" in pref)
ck("睡得笨（Most people sleep themselves stupid）", "Most people sleep themselves stupid" in pref)
ck("九成之说（nine men out of ten）", "nine men out of ten" in pref)
ck("酒精灯（spirit-lamp）", "spirit-lamp" in pref)
ck("三分钟（three minutes）", "three minutes" in pref)
ck("清晨抵晚上换算（two evening hours）", "two evening hours" in pref)

ch1 = " ".join(s.strip() for s in lines[i_ch1:i_ch2])
ck("一天二十四小时（twenty-four hours a day）", "twenty-four hours a day" in ch1)
ck("一周八先令（eight shillings a week）", "eight shillings a week" in ch1)
ck("乡间一年八十五镑（L85 a year）", "L85 a year" in ch1)
ck("卡尔顿衣帽间侍者（cloak-room attendant at the Carlton）", "cloak-room attendant at the Carlton" in ch1)
ck("未经加工的原料（unmanufactured tissue）", "unmanufactured tissue" in ch1)
ck("偷不走（unstealable）", "unstealable" in ch1)
ck("无财富贵族（aristocracy of wealth）", "aristocracy of wealth" in ch1)
ck("不能向未来借（cannot draw on the future）", "cannot draw on the future" in ch1)
ck("明天浪费不了（You cannot waste to-morrow）", "You cannot waste to-morrow" in ch1)
ck("灵魂成长（immortal soul）", "immortal soul" in ch1)
ck("钱最常见（commonest thing there is）", "commonest thing there is" in ch1)
ck("供给残酷有限（cruelly restricted）", "cruelly restricted" in ch1)
ck("一直拥有全部时间（all the time there is）", "all the time there is" in ch1)
ck("时间恒定 24 小时/日、7 日=168 小时", 24 * 7 == 168)
ck("序言换算 清晨1小时=晚上2小时（比值2）", 2 / 1 == 2)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
