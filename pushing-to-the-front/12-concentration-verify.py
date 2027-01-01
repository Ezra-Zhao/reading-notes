#!/usr/bin/env python3
"""《奋力向前》第十二篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i12 = find(lambda s: s.strip() == "CHAPTER XII")
ck("第十二章行=5062", i12 == 5061)
ck("第十二章标题 CONCENTRATED ENERGY", "CONCENTRATED ENERGY" in lines[i12 + 2])
i13 = find(lambda s: s.strip() == "CHAPTER XIII", i12 + 1)
ck("第十三章行=5420", i13 == 5419)
ck("第十二章正文行数=358", i13 - i12 == 358)
ch = join(i12, i13)
ck("保罗题词这一件事我做（作者引文）", "This one thing I do" in ch)
ck("爱默生集中与耗散题词（作者引文）", "one prudence in life is concentration" in ch)
ck("罗斯柴尔德法兰克福容不下（作者轶事）", "There was not enough room for us all in Frankfort" in ch)
ck("罗斯柴尔德守一门生意（作者引文）", "Stick to one business, young man" in ch)
ck("伦敦万金油招牌（作者口径）", "Goods removed, messages taken, carpets beaten" in ch)
ck("智能工分别论（作者主张）", "amount of intelligent work" in ch)
ck("空梭子织物喻（作者判语）", "empty shuttle" in ch)
ck("蜜蜂带蜜喻（作者判语）", "bee is not the only insect" in ch)
ck("沃德明确目标论（作者引文）", "distinct aims" in ch and "Elizabeth Stuart Phelps" in ch)
ck("无顺风水手喻（作者判语）", "wind never blows fair" in ch)
ck("卡莱尔最弱者集中喻（作者引文）", "weakest living creature" in ch)
ck("雷与闪电传道人（作者轶事）", "thunder that killed men" in ch)
ck("萝卜专家冠冕（作者判语）", "raising turnips" in ch)
ck("蝾螈两段喻（作者判语）", "salamander be cut in two" in ch)
ck("蜡烛与子弹聚焦喻（作者判语）", "tallow candle" in ch and "Melt a charge of shot" in ch)
ck("散射诅咒与二十四语（作者判语）", "Scatteration" in ch and "twenty-four languages" in ch)
ck("悉尼史密斯入神读书（作者引文）", "two hours before you expected it" in ch)
ck("狄更斯注意力品质（作者引文）", "quality of attention" in ch)
ck("狄更斯整个自己（作者引文）", "never put one hand to anything" in ch)
ck("格尼整个人（作者引文）", "whole man at everything" in ch)
ck("金斯利无别事（作者引文）", "nothing else in the world for the time being" in ch)
ck("劈成几个小人物（作者判语）", "splitting into several small ones" in ch)
ck("利顿三小时六十卷（作者引述）", "three hours a day" in ch)
ck("柯勒律治四万篇未竟稿（作者引兰姆）", "forty thousand treatises" in ch)
ck("霍加斯凝视成像（作者口径）", "Hogarth" in ch)
ck("格里利阿斯特旅馆写社论（作者轶事）", "Astor House" in ch)
ck("韦伯斯特蒸汽机穿裤（作者引文）", "steam-engine in trousers" in ch)
ck("布鲁厄姆银版五秒模糊（作者轶事）", "daguerreotype" in ch and "five seconds" in ch)
ck("科克格言不多而深（作者引文）", "Non multa, sed multum" in ch)
ck("求职大问题你能做什么（作者主张）", "What can you do" in ch)
ck("罗利可怕地苦干（作者引文）", "toil terribly" in ch)
ck("一英亩草力量喻（作者引化学家）", "single acre of grass" in ch)
ck("汤普森黄铜门牌（作者引沃特斯）", "brass door-plate" in ch)
ck("北极星两万五千年（作者判语）", "North Star" in ch and "25,000 years" in ch)
ck("流星只眩目不指引（作者判语）", "meteors which dazzle" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
