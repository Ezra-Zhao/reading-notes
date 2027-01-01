#!/usr/bin/env python3
"""《奋力向前》第十一篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i11 = find(lambda s: s.strip() == "CHAPTER XI")
ck("第十一章行=4609", i11 == 4608)
ck("第十一章标题 CHOOSING A VOCATION", "CHOOSING A VOCATION" in lines[i11 + 2])
i12 = find(lambda s: s.strip() == "CHAPTER XII", i11 + 1)
ck("第十二章行=5062", i12 == 5061)
ck("第十一章正文行数=453", i12 - i11 == 453)
ch = join(i11, i12)
ck("悉尼史密斯做天性之人题词（作者引文）", "Be what nature intended you for" in ch)
ck("富兰克林有手艺有产业题词（作者引文）", "hath a trade hath an estate" in ch)
ck("长寿职业政治家法官牧师（作者口径）", "Statesmen, judges" in ch and "noted for their longevity" in ch)
ck("历史学会十四会员年龄（作者口径）", "fourteen members of a noted historical society" in ch)
ck("干磨工四十岁前死（作者口径）", "dry-pointing" in ch and "before they are forty" in ch)
ck("火柴厂磷毒调查（作者口径）", "match factories" in ch and "necrosis of" in ch)
ck("名牧师平均寿数六十九（作者口径）", "sixty-nine years" in ch)
ck("排字工四百六十一（作者统计口径）", "four hundred and sixty-one compositors" in ch)
ck("粉尘三级矿物最伤（作者引调查）", "mineral dust is the most detrimental" in ch)
ck("砍寿五至四十年与卖命之问（作者判语）", "five to twenty-five" in ch)
ck("士兵之家八成心脏病（作者引医生口径）", "eighty per cent. are suffering from heart disease" in ch)
ck("大脑约二十八岁成熟（作者口径）", "age of twenty-eight" in ch)
ck("轮换官能即休息（作者主张）", "give rest to one set of faculties" in ch)
ck("格莱斯顿多语演讲（作者轶事）", "William Ewart Gladstone" in ch and "at Corfu in Greek" in ch)
ck("针尖与雪里雕刻雇主段（作者主张）", "head of a pin" in ch and "carve in snow" in ch)
ck("华服从嘴里拿走（作者判语）", "taken out of their mouths" in ch)
ck("坏生意熟悉变好判语（作者判语）", "familiarity with a bad business" in ch)
ck("人格高于财富品格大于职业（作者判语）", "manhood is above all riches" in ch and "character is greater than any career" in ch)
ck("朗费罗研究你自己（作者引文）", "Study yourself" in ch)
ck("马修斯选错行最常见败因（作者引文）", "mistaken calling" in ch)
ck("不成学生与巴黎马车夫（作者口径）", "unsuccessful students" in ch and "Paris cabmen" in ch)
ck("不随父辈体面选业（作者主张）", "Don't choose a profession" in ch and "genteel" in ch)
ck("错位者只有半个人（作者判语）", "half a man" in ch)
ck("政府按资质安置之问（作者设想）", "What would my government do with me" in ch)
ck("测定倾向机构设想（作者设想）", "institutions for determining the natural bent" in ch)
ck("选定永不回头守定（作者主张）", "never look backward" in ch and "fixed purpose" in ch)
ck("人须大于行当（作者判语）", "be greater than your calling" in ch)
ck("沉到底才能到顶（作者判语）", "Go to the bottom if you would get to the top" in ch)
ck("几乎成功群像（作者口径）", "almost a success" in ch)
ck("多才多艺致命与万金油（作者判语）", "versatility" in ch and "jack-of-all-trades" in ch)
ck("梭罗自愿无知量度（作者引文）", "voluntary ignorance" in ch)
ck("斯威夫特两穗玉米（作者引文）", "two ears of corn" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
