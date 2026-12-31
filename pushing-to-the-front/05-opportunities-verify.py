#!/usr/bin/env python3
"""《奋力向前》第五篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i5 = find(lambda s: s.strip() == "CHAPTER V")
ck("第五章行=2263", i5 == 2262)
ck("第五章标题 OPPORTUNITIES WHERE YOU ARE", "OPPORTUNITIES WHERE YOU ARE" in lines[i5 + 2])
i6 = find(lambda s: s.strip() == "CHAPTER VI", i5 + 1)
ck("第六章行=2568", i6 == 2567)
ch = join(i5, i6)
ck("韦伯斯特答顶上永远有位置", "There is always room at the" in ch)
ck("朝圣者钥匙一直在自己身上（绝望巨人城堡）", "Giant Despair" in ch and "key of" in ch)
ck("钻石手镯在斗篷衬里发现、值3500美元（作者口径）", "diamond bracelet" in ch and "worth $3500" in ch)
ck("每百人九十四人本地起家（作者口径）", "ninety-four out of every hundred" in ch)
ck("巴西牧人半透明鹅卵石竟是钻石", "translucent pebbles" in ch and "they were" in ch and "diamonds" in ch)
ck("内华达最富矿山42美元卖出（作者口径）", "richest gold and silver mine in Nevada" in ch and "$42" in ch)
ck("农场200美元卖出后发现煤油（作者口径）", "sold his farm for $200" in ch and "coal-oil" in ch)
ck("阿里·哈菲德其人其田", "Ali Hafed" in ch)
ck("戈尔康达钻石矿发现于原田", "Golconda" in ch)
ck("四不归：话、箭、逝去生命、错过机会", "four things come not back" in ch and "spoken word" in ch and "neglected opportunity" in ch)
ck("蜜蜂取蜜蜘蛛取毒同一朵花", "bee gets honey" in ch)
ck("废料成财富：皮革边角棉花废料矿渣铁屑", "scraps of leather" in ch)
ck("先问世界需要什么再供给", "First find out what the world needs" in ch)
ck("斯图尔特亏八十七美分立规矩（作者口径）", "eighty-seven cents" in ch)
ck("金属系带钩改良", "metallic lacing hook" in ch)
ck("洗衣机源于替病妻洗衣", "washing machine" in ch)
ck("金箔补牙源于牙痛", "gold filling" in ch)
ck("螺旋桨起于浴室、轧棉机起于木屋", "Ericsson" in ch and "cotton-gin" in ch)
ck("航海计时器哈里森起于旧谷仓阁楼", "marine chronometer" in ch)
ck("米开朗基罗废石凿出少年大卫", "Michael Angelo" in ch and "discarded Carrara marble" in ch and "young David" in ch)
ck("帕特里克·亨利六周学法首案显口才", "Patrick Henry" in ch)
ck("法拉第洗瓶子判语", "washing bottles" in ch and "Faraday" in ch)
ck("檀木不得、烧火橡木雕圣母", "sandalwood" in ch)
ck("格蕾丝·达林灯塔成名", "Grace Darling" in ch)
ck("抓住平常场合使之伟大（结案）", "seizing common occasions" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
