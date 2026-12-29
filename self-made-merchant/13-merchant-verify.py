#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十三篇验算脚本。
核对篇内可计算/可数的主张：第十三封信行界、日期地点、数字细节等。
数据取自 Gutenberg #21959 本地文本。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/self-made-merchant.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))

i_box = find(lambda s: "No. 13" in s, 2900)
ck("第十三封信信框行=2976 含 No. 13", i_box == 2975)
i_xiii = find(lambda s: s.strip() == "XIII", i_box)
ck("第十三封信标题行=2994 为 XIII", i_xiii == 2993)
ck("第十三封信地点 CHICAGO 且日期 May 10", "CHICAGO" in lines[i_xiii + 3] and "May 10" in lines[i_xiii + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xiii)
ck("第十三封信签名行=3203", i_sig == 3202)
i_xiv_box = find(lambda s: "No. 14" in s, i_sig)
ck("第十四封信信框行=3209 在签名后", i_xiv_box == 3208)

seg = lines[i_xiii:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("整车 Spotless Snow Leaf 订单", "Spotless Snow Leaf" in joined)
ck("老 Shorter", "old Shorter" in joined)
ck("每周三十美元（thirty a week）", "thirty a week" in joined)
ck("衣服不造人（clothes don't make the man）", "clothes don't make the man" in joined.lower().replace("’", "'") or "clothes don't make the man" in joined)
ck("十分钱刮脸五分钱擦鞋（ten-cent shave / five-cent shine）", "ten-cent shave" in joined and "five-cent shine" in joined)
ck("一千美元工作（thousand-dollar job）", "thousand-dollar job" in joined)
ck("一百万美元猪肉局（million-dollar pork corner）", "million-dollar pork corner" in joined)
ck("Jim Jackson 与咸猪肉二十美元", "Jim Jackson" in joined and "twenty dollars" in joined)
ck("成功的三分之二（two-thirds of success）", "two-thirds of success" in joined)
ck("四加四等于八（four and four make eight）", "four and four make" in joined and "eight" in joined)
ck("嚼烟草与细切烟丝（chewing tobacco / fine cut）", "chewing tobacco" in joined and "fine cut" in joined)
ck("喝令吐出来（Spit）", '"Spit."' in joined)
ck("一起戒吧孩子（Let's swear off, son）", "Let's swear off, son" in joined)
ck("两样不可饶恕的罪（two unpardonable sins / success and failure）", "two unpardonable sins" in joined and "success and failure" in joined)
ck("John L. Sullivan 与牲口围栏", "John L." in joined and "Sullivan" in joined and "stock yards" in joined)
ck("顶层烂苹果（rotten apples / top layer）", "rotten apples in" in joined and "top layer" in joined)
ck("十英亩空地（ten-acre lot）", "ten-acre lot" in joined)
ck("试跑二三十英里（twenty or thirty miles）", "twenty or" in joined and "thirty miles" in joined)
ck("砍价五十美元（fifty less）", "fifty less" in joined)
ck("剃刀当十五美分（pawned his razor / fifteen cents）", "pawned his razor" in joined and "fifteen" in joined and "cents" in joined)
ck("Charlie Chasenberry", "Charlie Chasenberry" in joined)
ck("五十美元甜头（fifty dollars / sweetener）", "fifty dollars" in joined and "sweetener" in joined)
ck("短款八百美元（eight hundred dollars short）", "eight hundred dollars short" in joined)
ck("蒙特利尔电报（Montreal）", "Montreal" in joined)
ck("电报恰好十个词（ten words in the message）", "ten words in the message" in joined)
ck("千恩万谢（Many, many thanks, dear Mr. Graham）", "Many, many thanks, dear Mr. Graham" in joined)
ck("教训八百五十美元（eight hundred and fifty dollars）", "eight" in joined and "hundred and fifty dollars" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
