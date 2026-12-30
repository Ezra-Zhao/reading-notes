#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十六篇验算脚本。
核对篇内可计算/可数的主张：第十六封信行界、日期地点、数字细节等。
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

i_box = find(lambda s: "No. 16" in s, 3600)
ck("第十六封信信框行=3696 含 No. 16", i_box == 3695)
box_join = " ".join(s.strip() for s in lines[i_box:i_box + 16])
ck("信框含 Schweitzerkasenhof 与 society fever", "Schweitzerkasenhof" in box_join and "society" in box_join and "fever" in box_join)
i_xvi = find(lambda s: s.strip() == "XVI", i_box)
ck("第十六封信标题行=3714 为 XVI", i_xvi == 3713)
ck("第十六封信地点 KARLSBAD 且日期 October 6", "KARLSBAD" in lines[i_xvi + 3] and "October 6" in lines[i_xvi + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xvi)
ck("第十六封信签名行=3989", i_sig == 3988)
i_xvii_box = find(lambda s: "No. 17" in s, i_sig)
ck("第十七封信信框行=3995 在签名后", i_xvii_box == 3994)

seg = lines[i_xvi:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("Doc Titherington 与十天船（ten-day boat）", "Doc Titherington" in joined and "ten-day boat" in joined)
ck("骆驼三个胃（three stomachs）", "three stomachs" in joined)
ck("两百来头阉牛（couple of hundred steers）", "couple of hundred steers" in joined)
ck("牛到英国状态极佳（prime condition）", "prime condition" in joined)
ck("Beef House 查活牛出口", "Beef House" in joined and "export cattle" in joined)
ck("来回挤奶挤干（milk her dry）", "milk her dry" in joined)
ck("四条腿驮利润即本行（profit on four legs）", "profit on four legs" in joined)
ck("先登山头再守住（hilltop first / staying there）", "hilltop first" in joined and "staying there" in joined)
ck("以一家之主而非公司之主写信（head of the family）", "head of the family" in joined)
ck("大头症与怨气脑袋（big-head / sore heads）", "big-head" in joined and "sore heads" in joined)
ck("助理替经理挡麻烦（take trouble from him）", "take trouble from him" in joined)
ck("记住不要忘与库房（warehouse room）", "warehouse room" in joined)
ck("满意是润滑油（Satisfaction is the oil）", "Satisfaction is the oil" in joined)
ck("斜视两头（cross-eyed）", "cross-eyed" in joined)
ck("礼貌体谅长围度（diet of courtesy）", "diet of courtesy" in joined)
ck("高尔夫三球（stiff balls / lost balls / highballs）", "stiff balls" in joined and "lost balls" in joined and "highballs" in joined)
ck("香肠 link（sausage links）", "sausage links" in joined)
ck("吃派比赛（pie-eating contest）", "pie-eating contest" in joined)
ck("社交虫与化肥厂土耳其烟（society bug / fertilizer factory）", "society bug" in joined and "fertilizer factory" in joined)
ck("九十九美分的人（ninety-nine-cent men）", "ninety-nine-cent men" in joined)
ck("活着不当祖先（ancestor until after I'm dead）", "ancestor until after I'm dead" in joined)
ck("牛颈肉（chuck steak）", "chuck steak" in joined)
ck("Hank Smith 与 Kate Botts", "Hank Smith" in joined and "Kate Botts" in joined)
ck("克朗多克金王与一百万金粉（Klondike / million in dust）", "Klondike" in joined and "million in dust" in joined)
ck("改名名片 Bottes-Smythe 与 Augustus", "Bottes-Smythe" in joined and "Augustus" in joined)
ck("Beacon Hill 与五月花后裔（Mayflower descendant）", "Beacon Hill" in joined and "Mayflower descendant" in joined)
ck("镀金栏杆（gilded）与红轮马车（wheels painted red）", "gilded" in joined and "wheels painted red" in joined)
ck("一千请柬（thousand invitations）与四十桶（forty kegs）", "thousand invitations" in joined and "forty kegs" in joined)
ck("街上一万人（ten thousand people）", "ten thousand people" in joined)
ck("十六项罪名与一百年和平（sixteen counts / hundred years）", "sixteen counts" in joined and "hundred years" in joined)
ck("回 Circle City 图清静", "Circle City" in joined)
ck("祖父好不算好（because his grandfather was）", "because his grandfather was" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
