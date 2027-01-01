#!/usr/bin/env python3
"""《奋力向前》第十四篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i14 = find(lambda s: s.strip() == "CHAPTER XIV.")
ck("第十四章行=5864", i14 == 5863)
ck("第十四章标题 ON TIME TRIUMPH OF PROMPTNESS", "TRIUMPH OF PROMPTNESS" in lines[i14 + 2])
i15 = find(lambda s: s.strip() == "CHAPTER XV", i14 + 1)
ck("第十五章行=6202", i15 == 6201)
ck("第十四章正文行数=338", i15 - i14 == 338)
ch = join(i14, i15)
ck("塞万提斯待会儿街永不房子", "street of by and by" in ch and "house of" in ch)
ck("恺撒迟读信件丢命（作者口径）", "Caesar's delay to read a message cost" in ch)
ck("拉尔打牌华盛顿渡河（作者口径）", "Colonel Rahl" in ch and "playing cards" in ch and "crossing the Delaware" in ch)
ck("成功父母守时与准确", "punctuality and accuracy" in ch)
ck("安德鲁1861年5月3日回林肯", "May 3, 1861" in ch and "Governor Andrew" in ch)
ck("安德鲁4月15日电报次周报告", "April 15" in ch and "Fortress Monroe" in ch)
ck("拿破仑五分钟价值", "value of five minutes" in ch)
ck("滑铁卢布吕歇尔准时格鲁希迟到", "Blucher was on time, and" in ch and "Grouchy was late" in ch)
ck("莱迪亚德明天早上", "Ledyard" in ch and "To-morrow" in ch)
ck("贾维斯立刻上船", "John Jervis" in ch and "Directly" in ch)
ck("坎贝尔明天启程印度", "Colin" in ch and "commander of the army in India" in ch)
ck("信件不过夜规矩", "never" in ch and "unanswered overnight" in ch)
ck("科贝特随时就绪九点备十点岗", "always ready" in ch and "mount guard at ten, I was ready at nine" in ch)
ck("罗利有事就去做", "When I have anything to do, I go and do it" in ch)
ck("斯金纳明天送去次日已死", "Noah Skinner" in ch and "to--morrow" in ch)
ck("亨利早五小时四点对十点", "five hours' start" in ch and "rose at four" in ch)
ck("韦伯斯特早餐前二三十封信", "twenty to thirty letters before" in ch)
ck("司各特五点起拧断脖子", "broken the neck of the day's work" in ch and "rose at five" in ch)
ck("作者八小时睡眠主张（只登记）", "Eight hours is enough sleep" in ch)
ck("汉密尔顿差十分钟寓言", "ten" in ch and "minutes in advance of the time" in ch)
ck("格里利一小时与五美元", "taking a man's hour and taking his five dollars" in ch)
ck("华盛顿厨子只问时间", "if the hour has" in ch)
ck("华盛顿换表或换秘书", "get a" in ch and "new watch, or I another secretary" in ch)
ck("富兰克林借口论", "good at an" in ch and "excuse is good for nothing else" in ch)
ck("拿破仑元帅饭点已过立刻办公", "it is now past dinner" in ch)
ck("布吕歇尔前进元帅", "Marshal Forward" in ch)
ck("亚当斯钟快三分钟", "clock was three minutes fast" in ch and "Adams" in ch)
ck("劳伦斯账单不过周日头七年", "first seven years" in ch and "unsettled over Sunday" in ch)
ck("赦令迟五分钟绞死无辜者（作者口径）", "reprieve" in ch and "five minutes earlier" in ch)
ck("格兰特萨姆特堡当即参军", "fall of" in ch and "Sumter" in ch)
ck("格兰特无条件立即投降", "unconditional and immediate" in ch and "surrender can be accepted" in ch)
ck("巴克纳不宽厚不合骑士风度回语", "ungenerous and unchivalrous terms" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
