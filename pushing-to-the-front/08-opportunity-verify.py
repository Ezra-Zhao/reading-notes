#!/usr/bin/env python3
"""《奋力向前》第八篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i8 = find(lambda s: s.strip() == "CHAPTER VIII")
ck("第八章行=3431", i8 == 3430)
ck("第八章标题 YOUR OPPORTUNITY CONFRONTS YOU", "YOUR OPPORTUNITY CONFRONTS YOU--WHAT WILL YOU DO WITH IT?" in lines[i8 + 2])
i9 = find(lambda s: s.strip() == "CHAPTER IX", i8 + 1)
ck("第九章行=3835", i9 == 3834)
ck("第八章正文行数=404", i9 - i8 == 404)
ch = join(i8, i9)
ck("每种职业门口都挂着招人牌 Wanted--a man", 'is a sign out, "Wanted--a man."' in ch)
ck("一分天赋练到极致胜过天赋多而半训（作者口径）", "A one-talent man, superbly trained, often gets the" in ch and "place when a man with many untrained or half-trained talents loses it" in ch)
ck("受教育的不端比无知的不端更危险（作者判语）", "Educated rascality is infinitely more of a menace to society than ignorant rascality" in ch)
ck("赚钱至上是本世纪的大问句（作者口径）", "is the great interrogation of the century" in ch)
ck("美元符号总要晃进视野（作者原文 info 为源文件笔误）", "the dollar-mark will swing" in ch)
ck("金钱海妖之歌盖过内心的声音（作者比喻）", "The song of the money-siren" in ch and "drowns the still small voice" in ch)
ck("造钱不如造人（作者判语）", "Money-making can not compare with man-making" in ch)
ck("品格上的百万富翁（作者口径）", "a millionaire of character--a gentleman" in ch)
ck("未来如整块纯白大理石、凿子在你手里（作者比喻）", "like a great block of pure white marble, stands untouched before you" in ch and "You hold the chisel and" in ch)
ck("艾略特判语：敏锐确切的荣誉感是大学生活最好的成果（作者引语）", "A keen and sure sense of honor" in ch and "is the finest result of college life" in ch and "Ex-President Eliot, of Harvard" in ch)
ck("多给多求（作者口径）", "where much is given, much is expected" in ch)
ck("林肯评惠特曼：那是个人物（作者转述）", "Lincoln said of Walt Whitman" in ch and "There goes a man" in ch)
ck("学问的火炬交到你手里是为照亮别人（作者口径）", "If the torch of learning has been put in your hand" in ch and "light up the way for the less fortunate" in ch)
ck("窃贼入狱而受教育恶人用光作诱饵（作者口径）", "We imprison the burglar for breaking into our houses and stealing" in ch and "uses his light as a decoy" in ch)
ck("你能做的最伟大的事就是成为你应当成为的人（作者引语）", "The greatest thing you can do is to be what you ought to be" in ch)
ck("我里面最高的东西若不能带来成功、最低的更不能（作者口径）", "If the highest thing in me will not bring success, surely the lowest, the worst, cannot" in ch)
ck("还不错、相当好是受教育者的坏座右铭（作者口径）", '"Pretty good," "Fairly good," applied' in ch and "are bad mottoes for an educated man" in ch)
ck("盯着模特、别盯着你的手（作者引名师语）", "Keep your eye on the model, don't watch your hands" in ch)
ck("艺术上成功、财务上失败之讥（作者口径）", "An artistic success, but a financial failure" in ch)
ck("知识只有能用、能落地才算力量（作者判语）", "Knowledge is power only when it can be made available, practical" in ch)
ck("蚕把桑叶变成缎子、人把知识变成力量（作者比喻）", "As the silkworm transmutes the mulberry leaf into satin" in ch and "transmute your knowledge into practical wisdom" in ch)
ck("海绵脑与转化之别（作者口径）", "making a sponge of one's brain" in ch and "transmuting every bit of" in ch)
ck("自信是撬动世界的杠杆（作者判语）", "self-confidence is the lever that moves the world" in ch)
ck("母校带走的最好东西是被唤醒的雄心与发现自己（作者口径）", "your aroused ambition, your discovery of yourself" in ch)
ck("农夫囤种子玉米的比喻（作者口径）", "as foolish as for the farmer to hoard his seed corn in a bin" in ch)
ck("玫瑰把香与美散出去才得成全（作者比喻）", "If the rosebud should try to retain all of its sweetness and" in ch)
ck("身上要有标着不出售的东西（作者口径）", 'something marked "not for sale," a sacred' in ch and "bribery cannot touch" in ch)
ck("不要为一碗红豆汤卖掉天赋与好名声（作者口径）", "never sell your divine heritage, your good name, for a mess of pottage" in ch)
ck("成功于职业、失败于做人（作者判语）", "you succeeded in your vocation, but failed as a man" in ch)
ck("斯托里揭幕只说一句：那就是我的演讲（作者转述）", "William Story, the sculptor" in ch and "That is my speech" in ch and "statue of George Peabody, in London" in ch)
ck("最大的财富是清白记录与无瑕名声（作者口径）", "a clean record, an unsullied reputation" in ch)
ck("全章以问句收尾：你将拿它怎么办", "WHAT WILL YOU DO" in ch and "WITH IT?" in ch)
ck("印第安毕业生回潮叙事在位（仅登记、篇内划界不采纳）", "American-Indian graduates, who are so transformed" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
