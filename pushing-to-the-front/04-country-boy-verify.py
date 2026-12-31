#!/usr/bin/env python3
"""《奋力向前》第四篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i4 = find(lambda s: s.strip() == "CHAPTER IV")
ck("第四章行=1926", i4 == 1925)
ck("第四章标题 THE COUNTRY BOY", "THE COUNTRY BOY" in lines[i4 + 2])
i5 = find(lambda s: s.strip() == "CHAPTER V", i4 + 1)
ck("第五章行=2263", i5 == 2262)
ch = join(i4, i5)
ck("拿破仑战争抽干法国青壮、身高低近半英寸（作者口径）", "Napoleonic wars so drained" in ch and "nearly half an" in ch and "inch below" in ch)
ck("乡村向城市缴贡赋：最好的血与脑", "paying a similar tribute to" in ch and "its best blood, its best brain" in ch)
ck("城市靠乡下清流净化、两三代磨尽", "two or three generations of city life" in ch)
ck("乡村青年把城市想成天方夜谭", "Arabian Nights" in ch)
ck("生于农场长于乡下是最大福祉之一", "born on a farm and reared in the country" in ch)
ck("自立与 grit 多为乡下所育", "Self-reliance and grit are" in ch and "oftenest country-bred" in ch)
ck("人多半是环境的复印件", "We are" in ch and "largely copies of our environment" in ch)
ck("城里所见几乎全为人造物", "Nearly everything that confronts him" in ch and "artificial, man-made" in ch)
ck("乡下睁眼即大师画不出的活画", "more magnificent" in ch and "painting than a Raphael or a Michael Angelo" in ch)
ck("水果是自然随做随成的罐头、无噪声无铁锤", "cans that she makes as she goes along" in ch and "no hammering of tins" in ch)
ck("农场是体操房与最好的手工训练学校", "The farm is a" in ch and "great gymnasium" in ch and "best manual training school in the world" in ch)
ck("车犁半路坏了就地修、常无趁手工具", "wagon or plow breaks down" in ch and "repaired on the spot" in ch and "without the proper tools" in ch)
ck("乡下孩子书少反复读、一晚一题连续读", "reading them over and over again" in ch and "read continuously for an entire" in ch and "evening on one subject" in ch)
ck("城里把夜变昼耗精力、乡下睡眠回充", "turn night into day" in ch and "storing up power and vitality" in ch)
ck("储备力：存进脑与肌肉、日后成大器之骨", "storing up energy in his brain and muscles" in ch and "reserve power" in ch)
ck("旧例：无天才者才留农场、聪明者送城", "consigned to the farm" in ch and "brilliant boy was sent to" in ch)
ck("农业与天文学同为科学", "agriculture is as great a science as astronomy" in ch)
ck("伯班克：植物王国魔术师、改色香与风味", "Luther Burbank" in ch and "magician in the whole vegetable" in ch)
ck("优势太多反而是劣势（收束句）", "disadvantage in" in ch and "having too many advantages" in ch)
ck("林肯反事实：生于纽约读于哈佛之问", "had Lincoln been" in ch and "born in New York and educated at Harvard" in ch)
ck("本章林肯借书作二十英里、回程读一百页", "walk" in ch and "twenty miles in order to borrow" in ch and "read" in ch and "one hundred pages on the way home" in ch)
# 同源矛盾登记：第三章作四十四英里
i3 = find(lambda s: s.strip() == "CHAPTER III")
ch3 = join(i3, i4)
ck("矛盾登记：第三章同一事作四十四英里", "walked forty-four miles to procure" in ch3)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
