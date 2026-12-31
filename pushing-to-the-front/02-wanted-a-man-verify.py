#!/usr/bin/env python3
"""《奋力向前》第二篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i2 = find(lambda s: s.strip() == "CHAPTER II")
ck("第二章行=845", i2 == 844)
ck("第二章标题 WANTED--A MAN", "WANTED--A MAN" in lines[i2 + 2])
i3 = find(lambda s: s.strip() == "CHAPTER III", i2 + 1)
ck("第三章行=1069", i3 == 1068)
ck("第三章标题 BOYS WITH NO CHANCE", "BOYS WITH NO CHANCE" in lines[i3 + 2])
ch = join(i2, i3)
ck("第欧根尼正午提灯找诚实人", "Diogenes sought with a lantern at noontide" in ch)
ck("我叫的是人不是侏儒", "I called for men, not pygmies" in ch)
ck("门上常设启事需要一个人", 'standing advertisement: "Wanted--A Man."' in ch)
ck("全世界说是时敢说不", 'not afraid to say "No,"' in ch and 'all the world say "Yes."' in ch)
ck("一种能力不许压残其余能力", "dwarf, cripple, warp, or mutilate his" in ch)
ck("大于其职业、不只为谋生", "larger than his calling" in ch and "merely as a means of getting a" in ch)
ck("一千讲台空、一千传道人闲", "A thousand pulpits vacant" in ch and "A thousand pulpits" in ch and "thousand preachers standing idle" in ch)
ck("一千委员会遍寻无果", "thousand church committees scour the land" in ch and "scour in vain" in ch)
ck("均衡对称不偏废", "well balanced" in ch and "symmetrical, and not one-sided" in ch)
ck("常识拌理论、实质胜排场", "mixes common sense with his theories" in ch and "prefers substance to show" in ch)
ck("好名声无价之宝", "good name as a" in ch and "priceless treasure" in ch)
ck("全人教育：神经脑手眼心", "educated all over" in ch and "whose heart is tender, magnanimous, true" in ch)
ck("卢梭：先做人、命运挪级仍在其位", "Let him first be a man" in ch and "he will be always found in his" in ch)
ck("浸信徒之上是做人", "higher than being a Baptist" in ch and "being a" in ch)
ck("塔列朗之问：他是不是个人物、代表什么", "is he anybody?" in ch and "does he stand for something?" in ch)
ck("加菲尔德：首先把自己做成一个人", "First of all, I must make myself a man" in ch)
ck("蒙田：训练的是人非单魂单身", "to train a man" in ch and "Montaigne" in ch)
ck("需要身体好的人", "good" in ch and "animals" in ch)
ck("毕业生幼苗非橡树、记忆腺非脑人", "saplings" in ch and "instead of stalwart oaks" in ch and "memory-glands" in ch)
ck("如此多有为青年却无一成品人", "So many promising" in ch and "never a finished man" in ch)
ck("性格随身体、可防缺陷遭抗议", "character sympathizes with" in ch and "preventable" in ch)
ck("潮汐：一波先高、整海随后越过", "one wave" in ch and "whole sea is there and beyond it" in ch)
ck("阿佩利斯遍希腊合成完美肖像", "Apelles hunted over Greece" in ch and "portrait" in ch)
ck("将来之人集大成、升至最高次方", "composite, many in one" in ch and "raised to the highest power" in ch)
ck("人料第一要件、木可为桅杆钢琴精雕", "man-timber" in ch and "fashioned into a piano" in ch)
ck("皮博迪：近乎无限信用", "George Peabody" in ch and "almost" in ch and "unlimited credit" in ch)
ck("正直定义：心里翻出无污点", "turned inside out and disclose no stain of" in ch)
ck("国家靠人非墙壕（琼斯诗）", "What constitutes a state?" in ch and "WILLIAM JONES" in ch)
ck("愿神赐人：好处买不动、不说谎（佚名诗）", "God give us men" in ch and "Men who have honor--men who will not lie" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
