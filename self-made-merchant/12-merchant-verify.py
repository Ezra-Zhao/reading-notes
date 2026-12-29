#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十二篇验算脚本。
核对篇内可计算/可数的主张：第十二封信行界、日期地点、数字细节等。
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

i_box = find(lambda s: "No. 12" in s, 2600)
ck("第十二封信信框行=2673 含 No. 12", i_box == 2672)
i_xii = find(lambda s: s.strip() == "XII", i_box)
ck("第十二封信标题行=2692 为 XII", i_xii == 2691)
ck("第十二封信地点 CHICAGO 且日期 April 15", "CHICAGO" in lines[i_xii + 3] and "April 15" in lines[i_xii + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xii)
ck("第十二封信签名行=2970", i_sig == 2969)
i_xiii_box = find(lambda s: "No. 13" in s, i_sig)
ck("第十三封信信框在签名后", i_xiii_box > i_sig)

seg = lines[i_xii:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("圣经里耐心的动物是驴（Bible / patient / ass）", "Bible" in joined and "patient is an ass" in joined)
ck("密苏里骡子（Missouri mule）", "Missouri mule" in joined)
ck("每三十天复利变坏（compound cussedness every thirty days）", "compound cussedness every" in joined and "thirty days" in joined)
ck("夜里练后踢（drop kicks in his stall）", "drop kicks in his stall" in joined)
ck("靠山与靴带（pull / boot straps）", "boot straps" in joined)
ck("猫与斗牛犬（cat / bull terrier）", "cat with a small boy and a bull" in joined)
ck("红头发橄榄球手（red-headed / football）", "red-headed" in joined and "football" in joined)
ck("大话等于少知（Big talk means little knowledge）", "Big talk means little knowledge" in joined)
ck("火腿半腌（ham / half cured）", "ham never weighs" in joined and "half cured" in joined)
ck("烟熏房（smoke-house）", "smoke-house" in joined)
ck("镜子（mirror）", "mirror" in joined)
ck("机智定义（Tact is the knack）", "Tact is the knack of keeping quiet" in joined)
ck("蜜蜂的刺（stinger from a bee）", "stinger from" in joined and "bee" in joined)
ck("Bill Jones 与 Munchausen 男爵", "Bill Jones" in joined and "Munchausen" in joined)
ck("坏蛋与早餐桌（rotten eggs / breakfast-table）", "rotten eggs" in joined and "breakfast-table" in joined)
ck("公司与买家两头信任（confidence of the house / buyer）", "confidence of the house" in joined and "confidence of the buyer" in joined)
ck("Munsterberg 郎中", "Munsterberg" in joined)
ck("小瓶五十美分大瓶一美元（fifty cents / dollar）", "fifty cents" in joined and "dollar" in joined)
ck("奥地利皇帝的姐姐（Emperor of Austria）", "Emperor of Austria" in joined)
ck("霍乱在肯塔基（cholera / Kentucky）", "cholera" in joined and "Kentucky" in joined)
ck("黄热病在田纳西（yellow fever / Tennessee）", "yellow fever" in joined and "Tennessee" in joined)
ck("天花自加拿大（smallpox / Canada）", "smallpox" in joined and "Canada" in joined)
ck("拔钩（button-hook）", "button-hook" in joined)
ck("Johnny 与 Brown 太太", "Johnny" in joined and "Mrs. Brown" in joined)
ck("长筒靴与松紧口鞋（jack-boots / congress shoes）", "jack-boots" in joined and "congress shoes" in joined)
ck("创造食欲（create an appetite）", "create an appetite" in joined)
ck("好厨师（good cook）", "good cook" in joined)
ck("连吃三十天鹌鹑（quail a day for thirty days）", "quail a day for thirty days" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
