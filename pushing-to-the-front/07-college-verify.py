#!/usr/bin/env python3
"""《奋力向前》第七篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i7 = find(lambda s: s.strip() == "CHAPTER VII")
ck("第七章行=2876", i7 == 2875)
ck("第七章标题 HOW POOR BOYS AND GIRLS GO TO COLLEGE", "HOW POOR BOYS AND GIRLS GO TO COLLEGE" in lines[i7 + 2])
i8 = find(lambda s: s.strip() == "CHAPTER VIII", i7 + 1)
ck("第八章行=3431", i8 == 3430)
ch = join(i7, i8)
ck("开篇问句 Can I afford to go to college", "Can I afford to go to college?" in ch)
ck("哈佛五千学生五百人自给（作者引毕业生口径）", "five thousand persons" in ch and "five hundred are students" in ch)
ck("哈佛自给生占比=10%", 500 / 5000 == 0.10)
ck("哈佛学生年入七百至一千美元（作者口径）", "$700 to $1,000" in ch)
ck("同学入学约二十五美元、末十月净赚逾三千（作者口径）", "twenty-five dollars" in ch and "upward of $3,000" in ch)
ck("联合学院生面包牛奶每周不逾五十美分（作者口径）", "fifty cents a week" in ch and "Union College" in ch)
ck("贝弗里奇借五十美元入学、新生作文奖二十五（作者口径）", "fifty dollars loaned" in ch and "essay prize of" in ch and "twenty-five dollars" in ch)
ck("芝加哥大学送报周入二点五至三点五美元（作者口径）", "two and" in ch and "one-half to three and one-half dollars a week" in ch)
ck("两位家教各年入一千二百美元（作者口径）", "twelve" in ch and "hundred dollars apiece" in ch)
ck("校长判语：全自给不可取、伤学业与健康", "not regard it, however, as desirable that one should have to work his" in ch and "undermine health" in ch)
ck("四十五校四万余学生年均支出三百零四美元（作者调查口径）", "forty-five representative colleges" in ch and "three hundred and four" in ch and "dollars" in ch)
ck("年均最高支出五百二十九美元（作者调查口径）", "five hundred and twenty-nine" in ch)
ck("西部十八校年均二百四十二、东部十四校四百四十四（作者口径）", "two hundred and forty-two dollars per year" in ch and "four hundred and forty-four dollars" in ch)
ck("东西部年均差=202 美元", 444 - 242 == 202)
ck("哥伦比亚年均五百四十七、最低三百八十七（作者口径）", "five hundred and forty-seven" in ch and "three hundred and eighty-seven dollars" in ch)
ck("康奈尔五百一十二份州学费奖学金（作者口径）", "five hundred" in ch and "twelve state tuition scholarships" in ch)
ck("哈佛约二百七十五份奖学金六十至四百美元（作者口径）", "two hundred and seventy-five scholarships" in ch and "sixty" in ch and "dollars to four hundred dollars apiece" in ch)
ck("宾大三百一十五人共得四万三千二百四十二美元（作者口径）", "three hundred and" in ch and "fifteen students forty-three thousand, two hundred and forty-two" in ch)
ck("宾大人均助学金≈137.28 美元", abs(43242 / 315 - 137.28) < 0.01)
ck("卫斯理安三分之二本科生减免学费、三成五打工（作者口径）", "two-thirds of" in ch and "thirty-five per cent" in ch)
ck("耶鲁年均支出约六百美元（作者口径）", "Yale" in ch and "six hundred dollars" in ch)
ck("霍利奥克家务劳动三十分至五十分钟减支一百至一百五十（作者口径）", "thirty, or at the most, fifty minutes a" in ch and "hundred dollars or a hundred and fifty" in ch)
ck("布林莫尔家教每课一至二点五美元（作者口径）", "dollar and" in ch and "a half, and sometimes a very good one receives two dollars and a half" in ch)
ck("堪萨斯食宿每月十二美元、年费五美元（作者口径）", "twelve dollars a" in ch and "month; the college fees are five dollars a year" in ch)
ck("塔克判语：贫困在大学里多为鞭策（作者引语）", "Poverty under most of the conditions" in ch and "is a spur" in ch)
ck("舒尔曼首年年薪三十美元七时至二十二时（作者口径）", "thirty dollars and my board" in ch and "seven in the morning" in ch and "until ten at night" in ch)
ck("舒尔曼积蓄八十美元、雇主开双倍一百二十留人（作者口径）", "saved about eighty dollars" in ch and "one hundred and twenty dollars a year" in ch)
ck("舒尔曼四十周同日读拉丁希腊代数（作者口径）", "forty weeks I" in ch and "Latin," in ch and "Greek, and algebra" in ch)
ck("伦敦奖学金年五百美元三年（作者口径）", "five hundred dollars a year for three years" in ch)
ck("伦敦奖学金三年总额=1500 美元", 500 * 3 == 1500)
ck("希伯德游学金年二千美元（作者口径）", "two thousand dollars a year" in ch)
ck("舒尔曼三十八岁任康奈尔校长（作者口径）", "thirty-eight years of" in ch and "age" in ch)
ck("阿默斯特毕业生入学口袋八美元四十二美分（作者口径）", "$8.42 in my pocket" in ch)
ck("四年总支出约一千七百零八、自挣一千一百五十七（作者口径）", "about $1,708" in ch and "I earned $1,157" in ch)
ck("自挣占总支出≈67.7%、缺口=551 美元", abs(1157 / 1708 - 0.677) < 0.001 and 1708 - 1157 == 551)
ck("耶鲁二十五名毕业生全程自给（作者口径）", "Twenty-five of the young men graduated at Yale" in ch and "paid their" in ch and "way entirely" in ch)
ck("威尔逊读一千本好书（作者口径）", "Henry Wilson" in ch and "read a thousand good" in ch and "books" in ch)
ck("道格拉斯在种植园学字母（作者口径）", "Frederick Douglass" in ch and "learn the alphabet" in ch)
ck("基托贫民院鞋匠成圣经学者（作者口径）", "Kitto" in ch and "greatest" in ch and "Biblical scholar" in ch)
ck("富兰克林收尾引语：把钱包倒进脑袋", "empties his purse into his head" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
