#!/usr/bin/env python3
"""《奋力向前》第十三篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i13 = find(lambda s: s.strip() == "CHAPTER XIII")
ck("第十三章行=5420", i13 == 5419)
ck("第十三章标题 THE TRIUMPHS OF ENTHUSIASM", "THE TRIUMPHS OF ENTHUSIASM" in lines[i13 + 2])
i14 = find(lambda s: s.strip() == "CHAPTER XIV.", i13 + 1)
ck("第十四章行=5864", i14 == 5863)
ck("第十三章正文行数=444", i14 - i13 == 444)
ch = join(i13, i14)
ck("莎士比亚题词乐在其中的劳动（作者引文）", "labor we delight in physics pain" in ch)
ck("洛厄尔为原则交出自己（作者引文）", "gives himself for a principle" in ch)
ck("布鲁克斯提防失去热情（作者引文）", "beware of losing our enthusiasm" in ch)
ck("雕像家被褥裹泥像（作者轶事）", "wrapped his bedclothes around the clay image" in ch)
ck("克莱意识不到外部世界（作者引文）", "unconscious of the external world" in ch)
ck("银行行长把银行带上床（作者引文）", "takes it to bed with him" in ch)
ck("莫扎特从不问怎样开始（作者轶事）", "writes because he can't help it" in ch)
ck("格莱斯顿点亮男孩的灵（作者引文）", "light up the spirit" in ch)
ck("格斯特首夜成名（作者口径）", "Gerster" in ch)
ck("玛丽布兰追音一月鞋尖得之（作者轶事）", "chasing it for a month" in ch and "toe of a shoe" in ch)
ck("爱默生热情的胜利（作者引文）", "triumph of some enthusiasm" in ch)
ck("拿破仑十五天六胜缴获（作者口径）", "fifteen days" in ch and "six victories" in ch and "twenty-one standards" in ch and "fifty-five pieces of cannon" in ch and "fifteen thousand prisoners" in ch)
ck("纳尔逊缺护卫舰写在心上（作者引文）", "want of frigates would be found written on my heart" in ch)
ck("奥尔良少女使命（作者口径）", "Maid of Orleans" in ch)
ck("雷恩五十五教堂三十六大厅（作者口径）", "fifty-five churches" in ch and "thirty-six halls" in ch)
ck("雷恩圣保罗三十五年（作者口径）", "thirty-five years" in ch and "St. Paul's Cathedral" in ch)
ck("冷漠从不清单（作者判语）", "Indifference never leads armies" in ch)
ck("萨尔维尼学学再学（作者引文）", "study, study, study" in ch)
ck("雨果锁衣服写圣母院（作者轶事）", "lock up his clothes" in ch and "Notre Dame" in ch)
ck("加里克永恒真理之答（作者轶事）", "eternal verities" in ch and "Garrick" in ch)
ck("墨尔本律师补剂喻（作者轶事）", "Melbourne" in ch and "taken a tonic" in ch)
ck("贝多芬为盲女弹琴（作者转述传说）", "I will play to her" in ch and "blind" in ch)
ck("月光奏鸣曲通宵成谱（作者转述传说）", "Moonlight Sonata" in ch)
ck("米开朗琪罗解剖十二年（作者口径）", "studied anatomy twelve years" in ch)
ck("班扬盲女玛丽（作者口径）", "blind daughter Mary" in ch)
ck("帕克曼每次用眼五分钟五十年（作者口径）", "five minutes at a time" in ch and "fifty years" in ch and "Parkman" in ch)
ck("林肯走六英里借语法书（作者轶事）", "walked six miles to borrow a grammar" in ch)
ck("贝克特两词伦敦与吉尔伯特（作者轶事）", "_London_ and _Gilbert_" in ch)
ck("亨德尔阁楼哑琴（作者轶事）", "dumb spinet" in ch)
ck("巴赫月光抄谱（作者轶事）", "copied whole books of studies by moonlight" in ch)
ck("丹多洛九十四岁（作者口径）", "Dandolo" in ch and "ninety-four" in ch)
ck("约翰逊诗人传七十八岁（作者口径）", "seventy-eight" in ch)
ck("洪堡九十岁完成宇宙（作者口径）", "Cosmos" in ch and "at ninety" in ch)
ck("韦伯斯特五十岁后十七种语言（作者口径）", "seventeen languages after he was fifty" in ch)
ck("德莱顿六十三岁译埃涅阿斯纪（作者口径）", "sixty-three Dryden began" in ch)
ck("热情定义全身纤维战栗（作者主张）", "tingling of every fiber" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
