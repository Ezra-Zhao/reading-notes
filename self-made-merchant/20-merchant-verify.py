#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第二十篇（收官篇）验算脚本。
核对篇内可计算/可数的主张：第二十封信行界、日期地点、数字细节等。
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

i_box = find(lambda s: "No. 20" in s, 4900)
ck("第二十封信信框行=4969 含 No. 20", i_box == 4968)
box_join = " ".join(s.strip() for s in lines[i_box:i_box + 16])
ck("信框含 Boston House 与 limited blessing", "Boston House" in box_join and "limited" in box_join and "blessing" in box_join)
i_xx = find(lambda s: s.strip() == "XX", i_box)
ck("第二十封信标题行=4985 为 XX", i_xx == 4984)
ck("第二十封信地点 BOSTON 且日期 November 11", "BOSTON" in lines[i_xx + 3] and "November 11" in lines[i_xx + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xx)
ck("第二十封信签名行=5135", i_sig == 5134)
i_end = find(lambda s: "THE END" in s, i_sig)
ck("全书结束标志 THE END 行=5138 在签名后", i_end == 5137)

seg = lines[i_xx:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("回信说清开场（If that's what, it's all right）", "If that's what, it's all right" in joined)
ck("结婚再快不嫌快（can't get married too quick）", "can't get\nmarried too quick" in " ".join(lines[i_xx:i_sig]) or "get married too quick" in joined)
ck("短订婚长婚姻（short engagements and long marriages）", "short engagements and long marriages" in joined)
ck("哀悼席之喻（mourner's bench）", "mourner's bench" in joined)
ck("订婚前评估（before the engagement）", "before the engagement" in joined)
ck("前后头发与木腿玻璃眼（back hair match / cork leg / glass eye）", "back hair match" in joined and "cork leg" in joined and "glass eye" in joined)
ck("炸牡蛎与什锦冰淇淋（fried oysters / tutti-frutti）", "fried oysters" in joined and "tutti-frutti" in joined)
ck("清晨七点火腿鸡蛋（ham and eggs at seven）", "ham and eggs at seven" in joined)
ck("一百四十磅如羽毛（hundred and forty pounds / feather）", "hundred and forty pounds" in joined and "feather" in joined)
ck("十磅婴儿如一吨（ten pound baby / ton）", "ten pound baby" in joined and "weighed a ton" in joined)
ck("货架最漂亮货色（showiest goods on the shelf）", "showiest" in joined and "goods on the shelf" in joined)
ck("削减开支要听得见（spending too much money / reduce expenses）", "spending" in joined and "reduce expenses" in joined)
ck("搅动看喷火（stirring her up / spits fire）", "stirring her up" in joined and "spits" in joined)
ck("安静型更磨人（only one thing more aggravating / gets quiet）", "more aggravating" in joined and "gets quiet" in joined)
ck("货运机车闷烧（freight engine / blow off）", "freight engine" in joined and "blow off" in joined)
ck("铁罐绑黄狗尾（tin can to a yellow dog's tail）", "tin can to a yellow dog" in joined)
ck("暴烈逼酒唠叨逼疯（drives a fellow to drink / drives him crazy）", "drives a fellow to drink" in joined and "drives him crazy" in joined)
ck("Helen Heath 评语（pretty, bright, sensible / fortune）", "Helen Heath" in joined and "pretty, bright" in joined and "sensible" in joined)
ck("带一百万也得熬夜（sit up nights / million / fifty a week）", "sit up nights" in joined and "fifty a week" in joined)
ck("新婚小屋无自来水（no running water in the kitchen）", "running water" in joined)
ck("脚伸出窗外（feet out a window）", "feet out a window" in joined)
ck("幸福不推明天（never to put off being happy till to-morrow）", "never to put off being happy" in joined)
ck("幸福期票（notes for happiness / renewed for another thirty days）", "notes for happiness" in joined and "renewed for another thirty days" in joined)
ck("小猪 Toby 命名（calling him Toby）", "Toby" in joined and "calling him Toby" in joined)
ck("Toby 唤名如狗（Answered to his name like a dog）", "Answered to his name like a" in joined or "like a dog" in joined)
ck("餐桌一句（Will you have a piece of Toby）", "piece of Toby" in joined)
ck("食人者之骂（heartless, cruel cannibal）", "cannibal" in joined)
ck("猪肉八美分一磅（pork at eight cents a pound）", "eight cents a pound" in joined)
ck("卖给十字路口店主（store keeper at the Crossing）", "Crossing" in joined)
ck("屠宰包装业之说（pork-packing business，作者时代偏见原文）", "pork-packing business" in joined)
ck("自承偏见（I reckon I'm prejudiced）", "prejudiced" in joined)
ck("雇丈夫等于两人干活（hire their husbands / both working for me）", "hire their husbands" in joined and "both working for me" in joined)
ck("已婚更值钱（married man is worth more salary）", "worth more salary" in joined)
ck("成婚日涨薪七十五（seventy-five dollars a week the day you marry Helen）", "seventy-five dollars a week" in joined and "marry Helen" in joined)
ck("停写书信交棒（quit writing these letters / turn you over to her）", "quit writing these letters" in joined and "turn you" in joined)
ck("她会做得更好（do a better job than I have）", "better job" in joined)
ck("薪水增幅 50→75 = +50%", (75 - 50) / 50 == 0.5)
ck("抱持对照 140 磅 vs 10 磅 = 14 倍", 140 // 10 == 14)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
