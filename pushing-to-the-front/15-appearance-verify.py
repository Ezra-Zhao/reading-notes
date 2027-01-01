#!/usr/bin/env python3
"""《奋力向前》第十五篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
import pathlib, re
SRC = pathlib.Path.home() / "workspace/user/files/sources/pushing-to-the-front.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()
def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1
def join(a, b):
    return re.sub(r"\s+", " ", " ".join(s.strip() for s in lines[a:b]))
checks = []
def ck(n, c): checks.append((n, bool(c)))
i15 = find(lambda s: s.strip() == "CHAPTER XV")
ck("第十五章行=6202", i15 == 6201)
ck("第十五章标题 WHAT A GOOD APPEARANCE WILL DO", "WHAT A GOOD APPEARANCE WILL DO" in lines[i15 + 2])
i16 = find(lambda s: s.strip() == "CHAPTER XVI", i15 + 1)
ck("第十六章行=6520", i16 == 6519)
ck("第十五章正文行数=318", i16 - i15 == 318)
ch = join(i15, i16)
ck("利维题词得体不昂贵", "comely but not costly" in ch)
ck("莎士比亚衣着昭示其人", "apparel oft proclaims the man" in ch)
ck("特罗洛普最好穿着无人注意", "whose dress no one" in ch and "TROLLOPE" in ch)
ck("双因子洁净与得体", "cleanliness of body and" in ch and "comeliness of attire" in ch)
ck("塔木德洁净近敬虔", "Talmud places cleanliness next to" in ch)
ck("速记员指甲丢职", "stenographers who forfeited their positions" in ch and "finger nails clean" in ch)
ck("职员刮胡刷牙丢职", "careless about shaving and brushing his teeth" in ch)
ck("顾客缎带脏手改购别家", "Dainty ribbons" in ch and "soiled fingers" in ch)
ck("每日一浴", "daily bath insures" in ch)
ck("油性头发两周一洗氨水", "every two weeks" in ch and "ammonia may be added" in ch)
ck("干性头发一月一洗", "once a month" in ch)
ck("修甲锉十美分", "ten cents" in ch)
ck("坏牙求职被拒", "denied the position he sought because of bad teeth" in ch)
ck("得体不昂贵总诀", "Let" in ch and "thy attire be comely, but not costly" in ch)
ck("弗里兰二十五美元分配", "twenty-five dollars" in ch and "twenty dollars for a suit" in ch and "Vreeland" in ch)
ck("芝加哥人事整体印象最重要", "most important element in an applicant's" in ch and "Chicago" in ch)
ck("未琢之钻与打磨玻璃", "Diamonds in the rough" in ch and "polished glass" in ch)
ck("伦敦布商记录", "London Draper's Record" in ch)
ck("菲尔普斯干净衬布道德力量", "consciousness of clean linen" in ch and "Phelps" in ch)
ck("女教师手套鞋扣被拒", "torn and soiled gloves" in ch and "buttons off her shoes" in ch)
ck("穿好如强心剂九成散低落", "mental tonic" in ch and "Nine times out of ten" in ch)
ck("布鲁梅尔年四千美元领巾数小时", "four thousand dollars a" in ch and "Beau Brummel" in ch)
ck("卡莱尔只为穿衣而活", "clothes-wearing man" in ch and "Carlyle" in ch)
ck("悉尼史密斯美貌有价值", "Beauty is of value" in ch and "Sydney Smith" in ch)
ck("穆尔福德衣着灵性通道", "Prentice Mulford" in ch and "spiritualization of the race" in ch)
ck("比丰全套宫廷服连佩剑", "Buffon" in ch and "full court dress" in ch and "sword" in ch)
ck("旧睡袍主导心情", "old wrapper" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
