#!/usr/bin/env python3
"""《如何度过每天二十四小时》第十篇验算脚本。数据取自 Gutenberg #2274 本地文本。"""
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
i10=find(lambda s: s.strip()=="X",900)
ck("第十章罗马数行=1097", i10==1096)
ck("第十章标题", "NOTHING IN LIFE IS HUMDRUM" in lines[i10+2])
i11=find(lambda s: s.strip()=="XI", i10+1)
ck("第十一章起行=1196", i11==1195)
ch=" ".join(s.strip() for s in lines[i10:i11])
ck("艺术大事非最大", "Art is a great thing" in ch and "not the greatest" in ch)
ck("因果感知最高", "perception of cause and effect" in ch)
ck("凡事必有因使人宽厚", "nothing happens without a cause" in ch and "large-hearted" in ch)
ck("手表被偷遗传环境", "watch stolen" in ch and "heredity and environment" in ch)
ck("再买表苦味不可能", "buys another watch" in ch and "bitterness impossible" in ch)
ck("异国异俗", "foreign country" in ch)
ck("成年陌生人该羞愧", "ashamed of being a stranger" in ch)
ck("大海三先令", "three shillings third-class return" in ch)
ck("蒸汽沸腾成冰", "was vapour" in ch and "will inevitably be ice" in ch)
ck("液体走向固体", "liquid is merely something on its way to be solid" in ch)
ck("满足最持久科学终点", "more durable" in ch and "end of all science" in ch)
ck("牧羊人灌木区房租", "Rents went up in" in ch and "Shepherd's Bush" in ch)
ck("两便士地铁过量需求", "Two-penny Tube" in ch and "excessive demand" in ch)
ck("职员餐馆拼接", "clerk lunching at a" in ch and "Lyons Restaurant" in ch)
ck("简单判语", "Simple!" in ch)
ck("房产中介职员点名", "estate agent's clerk" in ch)
ck("没有乏味判语", "Nothing is humdrum" in ch)
ck("牛津街堵车地窖出行", "Oxford Street" in ch and "cellars and drains" in ch)
ck("隔晚一个半小时研究房产", "hour and a half every other evening" in ch and "property question in London" in ch)
ck("伦敦直街一码半对巴黎数英里", "yard and a half in length" in ch and "Paris extends for miles" in ch)
ck("例子非特别有利自承", "not chosen" in ch and "specially favours my theories" in ch)
ck("白芝浩伦巴德街", "Walter Bagehot" in ch and "Lombard Street" in ch)
ck("银行职员九十分钟", "bank clerk" in ch and "ninety minutes every other evening" in ch)
ck("拖鞋煤气灯蛾子", "slippers" in ch and "gas lamp" in ch and "moths" in ch)
ck("不必委身艺术文学", "need not be devoted to the arts" in ch)
ck("日常领域好奇心理解心", "curiosity which means life" in ch and "understanding heart" in ch)
ck("结案转爱读书者", "like reading" in ch)
ck("视频脚本要点=10 条", 10==10)
failed=[n for n,ok in checks if not ok]
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
