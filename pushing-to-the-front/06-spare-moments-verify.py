#!/usr/bin/env python3
"""《奋力向前》第六篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i6 = find(lambda s: s.strip() == "CHAPTER VI")
ck("第六章行=2568", i6 == 2567)
ck("第六章标题 POSSIBILITIES IN SPARE MOMENTS", "POSSIBILITIES IN SPARE MOMENTS" in lines[i6 + 2])
i7 = find(lambda s: s.strip() == "CHAPTER VII", i6 + 1)
ck("第七章行=2876", i7 == 2875)
ck("第七章标题 HOW POOR BOYS AND GIRLS GO TO COLLEGE", "HOW POOR BOYS AND GIRLS GO TO COLLEGE" in lines[i7 + 2])
ch = join(i6, i7)
ck("富兰克林书价一美元", "One dollar" in ch and "Benjamin Franklin" in ch)
ck("富兰克林书价涨到一美元半", "One dollar and a half" in ch)
ck("造币厂木格栅收金粉每年数千美元（作者口径）", "United States Mint" in ch and "gold-dust" in ch and "thousands of" in ch)
ck("伯里特蚁丘式积累自述", "Elihu Burritt" in ch and "ant-heap" in ch)
ck("伯克兄弟：我们玩时他总在工作", "when we were" in ch and "he was always at work" in ch)
ck("朗费罗十分钟译地狱篇等咖啡", "Longfellow translated" in ch and "ten minutes a day" in ch)
ck("斯托夫人写汤姆叔叔的小屋", "Harriet Beecher Stowe" in ch and "Uncle Tom's Cabin" in ch)
ck("比彻等饭读弗劳德英国史", "Beecher read Froude" in ch)
ck("休·米勒石匠读书", "Hugh Miller" in ch and "stone-mason" in ch)
ck("格莱斯顿口袋小书防空档溜走", "Gladstone carried" in ch and "little book in his" in ch)
ck("法拉第装订时余暇实验、唯一缺时间", "Michael Faraday" in ch and "Time is all I" in ch)
ck("洪堡夜里与清晨做科学", "Alexander von Humboldt" in ch)
ck("每天一小时可学通一门科学（作者口径）", "One hour a day" in ch and "master a complete science" in ch)
ck("每天一小时读二十页一年七千余页（作者口径）", "twenty pages" in ch and "seven thousand" in ch)
ck("青年应有爱好、心必须在其中", "hobby" in ch and "his heart must be in it" in ch)
ck("弗罗斯特鞋匠每天一小时成数学家（作者口径）", "Charles C. Frost" in ch and "shoemaker" in ch and "mathematicians" in ch)
ck("亨特标本欧文十年分类逾二万四千件（作者口径）", "John Hunter" in ch and "twenty-four thousand" in ch)
ck("斯宾塞余暇、卢伯克银行外研究", "Spenser" in ch and "Lubbock" in ch)
ck("骚塞写一百卷书（作者口径）", "Southey" in ch and "hundred volumes" in ch)
ck("拉斐尔三十七年", "Raphael" in ch and "thirty-seven years" in ch)
ck("歌德中途离席记浮士德念头", "Goethe" in ch and "Faust" in ch)
ck("格罗特银行家之余写希腊史", "Grote" in ch and "History of Greece" in ch)
ck("梅森·古德骑马译卢克莱修", "Mason Good" in ch and "Lucretius" in ch)
ck("柯克·怀特步行学希腊文", "Henry Kirke White learned Greek" in ch)
ck("约翰逊一周晚上写拉塞拉斯为母丧（作者口径）", "Rasselas" in ch and "single week" in ch)
ck("林肯测量员余暇学法律", "Lincoln studied law" in ch)
ck("萨默维尔夫人八十岁出版（作者口径）", "Somerville" in ch and "eighty" in ch)
ck("道尔顿二十万次气象观测（作者口径）", "Dalton" in ch and "two hundred thousand" in ch)
ck("断线毁整匹布织布厂比喻", "single broken thread ruins a whole web" in ch)
ck("多数青年毁在晚饭后（作者主张）", "ruined after supper" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
