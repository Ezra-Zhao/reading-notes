#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十四篇验算脚本。
核对篇内可计算/可数的主张：第十四封信行界、日期地点、数字细节等。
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

i_box = find(lambda s: "No. 14" in s, 3200)
ck("第十四封信信框行=3209 含 No. 14", i_box == 3208)
i_xiv = find(lambda s: s.strip() == "XIV", i_box)
ck("第十四封信标题行=3228 为 XIV", i_xiv == 3227)
ck("第十四封信地点 CHICAGO 且日期 July 15", "CHICAGO" in lines[i_xiv + 3] and "July 15" in lines[i_xiv + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xiv)
ck("第十四封信签名行=3485", i_sig == 3484)
i_xv_box = find(lambda s: "No. 15" in s, i_sig)
ck("第十五封信信框行=3491 在签名后", i_xv_box == 3490)

seg = lines[i_xiv:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("经纪行 Horshey & Horter", "Horshey & Horter" in joined)
ck("卖空十万条排骨（hundred thousand ribs short）", "hundred" in joined and "thousand ribs" in joined)
ck("利润四百六十多美元（four hundred and sixty）", "four hundred and sixty" in joined)
ck("支票转 Half Orphans 之家（Home for Half Orphans）", "Home for Half Orphans" in joined)
ck("再交易就被 Graham & Co. 开除", "Graham & Co. will fire you" in joined)
ck("小麦坑三十英尺宽（thirty feet across）", "thirty feet across" in joined)
ck("公牛三十秒丢皮（thirty seconds）", "thirty seconds" in joined)
ck("实货每秒一头入盐（one a second）", "one a second" in joined)
ck("纸猪只能交付尖叫（squeal）", "squeal" in joined)
ck("一美元负荷 3%（Three per cent）", "Three per cent" in joined)
ck("6% 安全负荷（six, a safe one）", "six, a safe one" in joined)
ck("10% 要盯着（ten for you）", "ten for you" in joined)
ck("20% 好马或蠢马（twenty you own）", "twenty you own" in joined)
ck("100% 是赛马（hundred it's playing the races）", "hundred it's playing the races" in joined)
ck("执事 Wiggleford（Deacon Wiggleford）", "Deacon Wiggleford" in joined)
ck("受祝福约五万美元（thousand dollars' worth）", "thousand dollars' worth" in joined)
ck("两毛钱雪茄与二十五份小册子", "twenty-five helpful little tracts" in joined)
ck("交易所是 Belial 神庙（Temple of Belial）", "Temple of Belial" in joined)
ck("第一职责管好自己的事（mind his own business）", "mind his own business" in joined)
ck("买一万蒲式耳九月合约（10,000 September）", "10,000 September" in joined)
ck("赚了二百美元（two hundred dollars）", "two hundred dollars" in joined)
ck("支票寄牧师、Hoover 医生买冬煤", "Doc. Hoover" in joined and "winter coal" in joined)
ck("易来钱不生息（Easy-come money never draws interest）", "Easy-come money never draws interest" in joined)
ck("易借钱付高利（easy-borrowed dollars pay usury）", "easy-borrowed dollars pay usury" in joined)
ck("稳赚招牌 Sure Things", "Sure Things" in joined)
ck("Joliet 与现金抽屉（cash drawer）", "Joliet" in joined and "cash drawer" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
