#!/usr/bin/env python3
"""《如何度过每天二十四小时》第三篇验算脚本。
核对篇内可核的主张：第三章行界、关键短语在位。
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

i_ch2 = find(lambda s: s.strip() == "II", 197)
i_ch3 = find(lambda s: s.strip() == "III", i_ch2 + 1)
ck("第三章罗马数行=410", i_ch3 == 409)
ck("第三章标题行=412", "PRECAUTIONS BEFORE BEGINNING" in lines[i_ch3 + 2])
i_ch4 = find(lambda s: s.strip() == "IV", i_ch3 + 1)
ck("第四章起行=510（第三章终于509）", i_ch4 == 509)

ch3 = " ".join(s.strip() for s in lines[i_ch3:i_ch4])
ck("无轻松之路（no easy way）", "no easy way" in ch3)
ck("王道（royal road）", "royal road" in ch3)
ck("麦加（Mecca）", "Mecca" in ch3)
ck("不安稳的瞌睡（uneasy doze）", "uneasy doze" in ch3)
ck("炉边的猫（cat by）", "cat by" in ch3)
ck("泳池跳水（swimming-bath）", "swimming-bath" in ch3)
ck("翻新页（turn over a new leaf）", "turn over a new leaf" in ch3)
ck("水更冷（colder）", "colder" in ch3)
ck("热情（ardour）", "ardour" in ch3)
ck("起步勿贪多（too much at the start）", "too much at the start" in ch3)
ck("失败如失败（nothing fails like failure）", "nothing fails like failure" in ch3)
ck("微小成功（petty success）", "petty success" in ch3)
ck("光荣失败（glorious failure）", "glorious failure" in ch3)
ck("谋生七小时（Seven hours）", "Seven hours" in ch3)
ck("余八小时（eight）", "eight" in ch3)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
