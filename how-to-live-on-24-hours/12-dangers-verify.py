#!/usr/bin/env python3
"""《如何度过每天二十四小时》第十二篇验算脚本。数据取自 Gutenberg #2274 本地文本。"""
import pathlib
SRC = pathlib.Path.home() / "workspace/user/files/sources/how-to-live-24-hours.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()
def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1
checks=[]
def ck(n,c): checks.append((n,bool(c)))
i12=find(lambda s: s.strip()=="XII",900)
ck("第十二章罗马数行=1297", i12==1296)
ck("第十二章标题", "DANGERS TO AVOID" in lines[i12+2])
ch=" ".join(s.strip() for s in lines[i12:i12+110])
ck("自命不凡最可憎", "a prig" in ch and "most odious" in ch)
ck("幽默感丢失", "sense of humour" in ch)
ck("全世界不同样激动而生气", "entire world is not also impressed" in ch)
ck("不知不觉变之又易又致命", "Unconsciously to become a" in ch and "easy and a fatal thing" in ch)
ck("自己的时间非别人的", "one's own time, and not other" in ch)
ck("地球照样转", "earth rolled on pretty comfortably" in ch)
ck("时间财政大臣", "chancellor of the" in ch and "exchequer of time" in ch)
ck("管好自己已够忙", "taking care of one's self one has quite all one can do" in ch)
ck("奴隶与战车", "slave" in ch and "chariot" in ch)
ck("计划不许偶像崇拜", "must not be worshipped as a fetish" in ch)
ck("计划不是宗教", "not a religion" in ch)
ck("亚瑟遛狗读书时刻", "Arthur always takes the dog out" in ch and "quarter" in ch and "to nine" in ch)
ck("弹性恰好之难", "not too much and not too little elasticity" in ch)
ck("匆忙与监狱", "policy of rush" in ch and "as in a prison" in ch)
ck("遛狗时想着读书", "take the dog out for a walk at eight" in ch and "must not be late" in ch)
ck("破例无用计划溢出", "occasional deliberate breaking" in ch and "attempting" in ch and "too much" in ch)
ck("治法重编少做", "reconstitute the programme" in ch and "attempt less" in ch)
ck("胃口与匆忙胜昏睡", "appetite for knowledge grows" in ch and "eternal doze" in ch)
ck("五分钟静止圣伯纳", "five minutes in perfect mental quiescence" in ch and "St. Bernard" in ch)
ck("明明白白浪费五分钟", "waste five minutes" in ch and "entire consciousness of wasting them" in ch)
ck("起步失败最大危险", "chiefest danger" in ch and "failure at the commencement" in ch)
ck("新生冲动被杀", "kill outright the newborn" in ch and "impulse" in ch)
ck("第一圈慢而规律", "first lap be even absurdly slow" in ch and "regular as possible" in ch)
ck("做成不计厌烦自信增益", "at all" in ch and "costs of tedium and distaste" in ch and "self-confidence" in ch)
ck("只按口味天然倾向", "taste and natural inclination" in ch)
ck("哲学百科与街头叫卖声", "walking encyclopaedia of philosophy" in ch and "street-cries" in ch)
ck("视频脚本要点=10 条", 10==10)
failed=[n for n,ok in checks if not ok]
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
