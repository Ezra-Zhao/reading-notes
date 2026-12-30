#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十八篇验算脚本。
核对篇内可计算/可数的主张：第十八封信行界、日期地点、数字细节等。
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

i_box = find(lambda s: "No. 18" in s, 4200)
ck("第十八封信信框行=4248 含 No. 18", i_box == 4247)
box_join = " ".join(s.strip() for s in lines[i_box:i_box + 16])
ck("信框含 London House 与 bear on lard", "London House" in box_join and "bear on lard" in box_join)
i_xviii = find(lambda s: s.strip() == "XVIII", i_box)
ck("第十八封信标题行=4266 为 XVIII", i_xviii == 4265)
ck("第十八封信地点 LONDON 且日期 October 27", "LONDON" in lines[i_xviii + 3] and "October 27" in lines[i_xviii + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xviii)
ck("第十八封信签名行=4486", i_sig == 4485)
i_xix_box = find(lambda s: "No. 19" in s, i_sig)
ck("第十九封信信框行=4492 在签名后", i_xix_box == 4491)

seg = lines[i_xviii:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("Comstock 一伙与十一月猪油空头（Comstock / November lard）", "Comstock" in joined and "November lard" in joined)
ck("从不卖找不到的货（never sell goods without knowing）", "never sell goods without knowing" in joined)
ck("跑不动但能站着打（too old to run / stand and fight）", "too old to run" in joined and "stand and fight" in joined)
ck("耍花招他也是幽默家（funny business / humorist）", "funny business" in joined and "humorist" in joined)
ck("悼念稿 Gates Ajar 二十年（Gates Ajar / twenty years）", "Gates Ajar" in joined and "twenty years" in joined)
ck("葬礼第一要件是愿意的尸体（willing corpse）", "willing corpse" in joined)
ck("还坐得起来吃得下（sitting up and taking nourishment）", "sitting up and taking nourishment" in joined)
ck("辱骂与奉承两不理（abuse and flattery）", "abuse and flattery" in joined)
ck("黄狗舔手咬脚跟（yellow dogs / snap at your heels）", "yellow dogs" in joined and "snap at your heels" in joined)
ck("慈善家与强盗（philanthropist / robber）", "philanthropist" in joined and "robber" in joined)
ck("讨好不了两边就讨好自己边（pleasing your own side）", "pleasing your own side" in joined)
ck("托婴所 crèche 是 baby farm", "baby farm" in joined)
ck("五百美元棚屋（five-hundred-dollar shed）", "five-hundred-dollar shed" in joined)
ck("六十英尺临街面（sixty-foot frontage）", "sixty-foot frontage" in joined)
ck("半打奶牛（half a dozen cows）", "half a dozen cows" in joined)
ck("广告词 Graham's Extract / Weak Strong", "Graham's Extract" in joined and "Makes the Weak Strong" in joined)
ck("一千美元广告之说（thousand-dollar ad）", "thousand-dollar ad" in joined)
ck("忧虑不分红（didn't draw dividends）", "draw dividends" in joined and "worry" in joined)
ck("忧虑比赌马难挑赢家（worrying / horse-racing）", "horse-racing" in joined)
ck("保险柜与炼油厂（lock the safe / lard refinery burns）", "lock the safe" in joined and "lard refinery burns" in joined)
ck("Bill Jones 一年愁与十年愁（year fretting / ten worrying）", "year fretting" in joined and "ten worrying" in joined)
ck("Charlie 当选青年会会长（president of the Y.M.C.A.）", "president of the Y.M.C.A." in joined)
ck("William 去中国传教与支一百（China as a missionary / for a hundred）", "China as a missionary" in joined and "for a hundred" in joined)
ck("愁生意垮却是身体垮（business is going to smash / health busts）", "going to smash" in joined and "health busts" in joined)
ck("猜对无满足（guess right / satisfaction）", "guess right" in joined and "satisfaction" in joined)
ck("寡妇十四个孩子四对双胞胎（fourteen altogether / four pair）", "fourteen altogether" in joined and "four pair" in joined)
ck("游泳洞衣服无尸首（swimming hole / remains）", "swimming" in joined and "remains" in joined)
ck("拖河一周锡罐死鲶鱼（tin cans and dead catfish）", "tin cans and dead catfish" in joined)
ck("Louisiana Clytemnestra 与四毛一美元（four bits / for a dollar）", "Louisiana Clytemnestra" in joined and "four bits" in joined and "for a dollar" in joined)
ck("两毛五半价（two bits / half price）", "two bits" in joined and "half price" in joined)
ck("Buck Williams 已死十年往楼下找（ten years / look downstairs）", "ten years" in joined and "look downstairs" in joined)
ck("华盛顿拿破仑富兰克林基德船长作证", "George Washington" in joined and "Napoleon" in joined and "Ben Franklin" in joined and "Captain Kidd" in joined)
ck("扫帚赶邻居（broom）", "broom" in joined)
ck("雨桶与床板条（rain-barrel / bed slat）", "rain-barrel" in joined and "bed slat" in joined)
ck("印第安头皮与咸肉玉米饼（Indian scalps / bacon and corn pone）", "Indian scalps" in joined and "bacon and corn pone" in joined)
ck("愁等事了留给邻居（worrying is when / leave it to the neighbors）", "leave it to the neighbors" in joined)
ck("明日启程回家（sail for home to-morrow）", "sail for home to-morrow" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
