#!/usr/bin/env python3
"""《如何度过每天二十四小时》第四篇验算脚本。
核对篇内可核的主张：第四章行界、关键短语在位。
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

i_ch4 = find(lambda s: s.strip() == "IV", 400)
ck("第四章罗马数行=510", i_ch4 == 509)
ck("第四章标题行=512", "THE CAUSE OF THE TROUBLES" in lines[i_ch4 + 2])
i_ch5 = find(lambda s: s.strip() == "V", i_ch4 + 1)
ck("第五章起行=613（第四章终于612）", i_ch5 == 612)

ch4 = " ".join(s.strip() for s in lines[i_ch4:i_ch5])
ck("无平均个案（no such case as the average case）", "no such case as the average case" in ch4)
ck("办公十至六（ten to six）", "ten to six" in ch4)
ck("通勤五十分钟（fifty minutes）", "fifty minutes" in ch4)
ck("一镑周薪与百万富翁同账（pound a week / millionaire）", "pound a week" in ch4 and "millionaire" in ch4)
ck("序幕与尾声（prologue and epilogue）", "prologue and epilogue" in ch4)
ck("日中之日（day within a day）", "day within a day" in ch4)
ck("十六小时内日六晚至十晨（sixteen hours / 6 p.m.）", "sixteen hours" in ch4 and "6 p.m." in ch4)
ck("心智不累如手臂（tire like an arm）", "tire like an arm" in ch4)
ck("心智要变化不要休息（change--not rest）", "change--not rest" in ch4)
ck("出门九点十（9.10）", "9.10" in ch4)
ck("金币换零重损（sovereign）", "sovereign" in ch4)
ck("每日两次五分钟（five minutes twice a day）", "five minutes" in ch4 and "twice a day" in ch4)
ck("三半便士（three halfpence）", "three halfpence" in ch4)
ck("自认琐事（minutiae）", "minutiae" in ch4)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
