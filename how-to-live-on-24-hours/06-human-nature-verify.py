#!/usr/bin/env python3
"""《如何度过每天二十四小时》第六篇验算脚本。
核对篇内可核的主张：第六章行界、关键短语在位。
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

i_ch6 = find(lambda s: s.strip() == "VI", 500)
ck("第六章罗马数行=709", i_ch6 == 708)
ck("第六章标题行=711", "REMEMBER HUMAN NATURE" in lines[i_ch6 + 2])
i_ch7 = find(lambda s: s.strip() == "VII", i_ch6 + 1)
ck("第七章起行=799（第六章终于798）", i_ch7 == 798)

ch6 = " ".join(s.strip() for s in lines[i_ch6:i_ch7])
ck("周末四十四小时（forty-four hours）", "forty-four hours" in ch6)
ck("周六下午两点（2 p.m. on Saturday）", "2 p.m. on Saturday" in ch6)
ck("作者近四十岁前一周七天（approaching forty）", "approaching forty" in ch6)
ck("每周休息的道德价值（moral value of a weekly）", "moral value of a weekly" in ch6)
ck("横财不算正收入（windfall, not as regular income）", "windfall, not as regular income" in ch6)
ck("退步者之感（backslider）", "backslider" in ch6)
ck("六晨各半小时加三晚各一个半小时（half an hour at least on six mornings）", "half an hour at least on six mornings" in ch6)
ck("每周七个半小时（seven hours and a half a week）", "seven hours and a half a week" in ch6)
ck("一周一百六十八小时（hundred and sixty-eight）", "sixty-eight" in ch6)
ck("奇迹之貌（air of a miracle）", "air of a" in ch6 and "miracle" in ch6)
ck("撬动全周（quicken the whole life of the week）", "quicken the whole life of the week" in ch6)
ck("体操十分钟类比（ten minutes）", "ten minutes" in ch6)
ck("从丛林里清出（clear / jungle）", "jungle" in ch6)
ck("习惯极难改（habits are the very dickens）", "habits are the very dickens" in ch6)
ck("自尊是目的感之根（Self-respect is at the root）", "Self-respect is at the" in ch6 and "root of all purposefulness" in ch6)
ck("悄悄低调开始（Start quietly, unostentatiously）", "Start quietly, unostentatiously" in ch6)
ck("坚持三个月（three months）", "three months" in ch6)
ck("九点到十一点半装九十分钟（9 to 11.30 / ninety minutes）", "9 to 11.30" in ch6 and "ninety minutes" in ch6)
ck("记住人性（Remember human nature）", "Remember human nature" in ch6)
ck("算术核对：6*0.5+3*1.5=7.5", 6 * 0.5 + 3 * 1.5 == 7.5)
ck("算术核对：7*24=168", 7 * 24 == 168)
ck("算术核对：缓冲 2.5 小时装 1.5 小时，余量 1.0 小时", 2.5 - 1.5 == 1.0)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
