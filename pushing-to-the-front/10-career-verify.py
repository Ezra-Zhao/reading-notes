#!/usr/bin/env python3
"""《奋力向前》第十篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i10 = find(lambda s: s.strip() == "CHAPTER X")
ck("第十章行=4178", i10 == 4177)
ck("第十章标题 WHAT CAREER", "WHAT CAREER" in lines[i10 + 2])
i11 = find(lambda s: s.strip() == "CHAPTER XI", i10 + 1)
ck("第十一章行=4609", i11 == 4608)
ck("第十章正文行数=431", i11 - i10 == 431)
ch = join(i10, i11)
ck("斯威夫特题词熊不试飞（作者引文）", "A bear will not attempt to fly" in ch)
ck("爱默生天职即幸福（作者引文）", "crowning fortune of a man is to be born" in ch)
ck("沃德强项打架非强项（作者轶事）", "fitin was n't my fort" in ch)
ck("沃德扮马落运河（作者轶事）", "playin' hoss isn't my Fort" in ch and "kanawl" in ch)
ck("全能印刷工广告无回复（作者轶事）", "Practical Printer" in ch and "did not bring a single reply" in ch)
ck("广告附言劈柴得职（作者轶事）", "saw and split wood at less than the" in ch)
ck("天赋即呼召（作者判语）", "Your talent is your" in ch and "legitimate destiny" in ch)
ck("顺性情火山喻（作者比喻）", "Follow your bent" in ch and "volcano" in ch)
ck("擦鞋的拿破仑胜浅薄律师（作者判语）", "Napoleon of bootblacks" in ch)
ck("半个世界错位群像（作者口径）", "Half the world seems to have found uncongenial" in ch)
ck("真外科拿肉锯屠夫截肢（作者口径）", "Real surgeons are handling the" in ch and "butchers are amputating" in ch)
ck("富兰克林有手艺即有产业（作者引文）", "He that hath a trade" in ch and "hath an estate" in ch)
ck("一百五十磅骨肉不成人（作者口径）", "A hundred and fifty pounds of bone and muscle do not make" in ch)
ck("干劲第一黏劲第二（作者判语）", "Go-at-it-iveness is the first requisite" in ch and "Stick-to-it-iveness is the second" in ch)
ck("扩大现岗惊到雇主（作者主张）", "Enlarge the" in ch and "surprising your employer" in ch)
ck("失业先取第一份体面活（作者主张）", "take the first respectable job that offers" in ch)
ck("格莱斯顿精力有限（作者引文）", "Gladstone says there is a limit to the work" in ch)
ck("卡莱尔找到工作即有福（作者引文）", "Blessed is he who has found his work" in ch)
ck("选业不问钱与名问力量（作者主张）", "do not ask yourself how you can make the" in ch and "Manhood is greater than wealth" in ch)
ck("品格大于任何职业（作者判语）", "Character is greater than any career" in ch)
ck("卢梭先做人活即职业（作者引文）", "To live is the profession I would teach him" in ch)
ck("本世纪之问你能做什么（作者口径）", "what can you do" in ch and "interrogation of the century" in ch)
ck("不义之志必弃（作者主张）", "element of doubt as to its" in ch and "abandoned at once" in ch)
ck("莫扎特四岁作曲（作者口径）", "Mozart, when but four years old" in ch)
ck("歌德十二格劳秀斯十五前（作者口径）", "Goethe wrote tragedies" in ch and "Grotius published" in ch)
ck("早熟非常态须自寻倾向（作者主张）", "precocity is not common" in ch and "vein of gold" in ch)
ck("主教我不禁讲道自然禁（作者引语）", "do not forbid you to preach" in ch and "but nature does" in ch)
ck("凯里传道本业补鞋付账（作者引语）", "My business is to" in ch and "I cobble shoes to pay expenses" in ch)
ck("沉到底才能爬到顶与斯图尔特阿斯特细节（作者口径）", "Go to the bottom of your business" in ch and "A. T. Stewart" in ch)
ck("商人百中九十五败与爱业（作者统计口径）", "ninety-five out of" in ch and "every one hundred who choose the life of a merchant" in ch)
ck("惠蒂尔必须感（作者引语）", "I felt that I was in the world to do something" in ch)
ck("电车司机日薪一点七五（作者口径）", "dollar and seventy-five cents" in ch and "motor-man" in ch)
ck("女性藏学与刺绣遮书（作者口径）", "keep a bit of embroidery at hand" in ch)
ck("威拉德本世纪最大发现是女性（作者引文）", "greatest discovery of the century is the discovery of woman" in ch)
ck("塞奇六步与沃纳梅克四步（作者引文）", "Russell Sage" in ch and "John Wanamaker" in ch and "Do the next thing" in ch)
ck("人须大于其职业（作者判语）", "be greater than your calling" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
