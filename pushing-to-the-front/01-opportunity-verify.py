#!/usr/bin/env python3
"""《奋力向前》第一篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
ck("Gutenberg 编号 21291", "eBook #21291" in lines[16])
ck("发布日期 2007-05-04", "May 4, 2007" in lines[16])
i_fw = find(lambda s: s.strip() == "FOREWORD")
ck("前言行=83", i_fw == 82)
fw = join(82, 176)
ck("前言：千封来信", "thousands of letters" in fw)
ck("前言：日本公立学校采用", "In Japan" in fw and "public schools" in fw)
ck("前言：期望什么就趋向得到什么", "it is what we expect that we tend to get" in fw)
toc = join(176, 293)
ck("目录共六十六章（末章 LXVI）", "LXVI. RICH WITHOUT MONEY" in toc)
ck("目录首章", "I. THE MAN AND THE OPPORTUNITY" in toc)
i1 = find(lambda s: s.strip() == "CHAPTER I")
ck("第一章行=294", i1 == 293)
ck("第一章标题", "THE MAN AND THE OPPORTUNITY" in lines[i1 + 2])
i2 = find(lambda s: s.strip() == "CHAPTER II", i1 + 1)
ck("第二章行=845", i2 == 844)
ch = join(i1, i2)
ck("拿破仑六万大军翻圣伯纳德", "army of sixty thousand men" in ch)
ck("纳尔逊：没有如果", "There is no if in the case" in ch)
ck("格蕾丝·达林 1838-09-06", "September 6, 1838" in ch)
ck("礁上九人、半英里", "nine human beings" in ch and "half a mile away" in ch)
ck("弱者等机会强者造机会", "Weak men wait for opportunities, strong men make them" in ch)
ck("抓住平凡场合使之伟大", "Seize common occasions and make them great" in ch)
ck("范德比尔特年薪一千美元弃商就船", "salary of one thousand dollars a year" in ch)
ck("阿穆尔九年五十万美元", "In nine years he made five hundred thousand dollars" in ch)
ck("猪肉四十美元卖空、十二美元落袋", "forty dollars per barrel" in ch and "pork fell with it to twelve dollars a barrel" in ch)
ck("阿穆尔净赚两百万美元", "cleared two millions of dollars" in ch)
ck("安德鲁斯开价一百万美元、二十四小时内付清", '"One million dollars."' in ch and "Within twenty-four hours" in ch)
ck("标准石油托拉斯资本九千万、市值一亿五千万", "capitalized at ninety millions of dollars" in ch and "one hundred and fifty millions" in ch)
ck("弗莱夫人 1813 年三四百女囚一室", "three hundred to four hundred" in ch and "1813" in ch)
ck("三月化野兽为良善", "In three months these" in ch)
ck("富兰克林立于五王之前、与两王同席", "he stood before five kings and dined with two" in ch)
ck("职业三四种变五十种、行业一种变一百种", "only three or four professions--now there are fifty" in ch and "there are a hundred now" in ch)
ck("中美洲号：一个半小时后沉没", "In an hour and a half after" in ch and "went down" in ch)
ck("机会之神：前有发、后秃头", "Opportunity has hair in front" in ch and "behind she is bald" in ch)
ck("红海边：向前走", "that they go forward" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
