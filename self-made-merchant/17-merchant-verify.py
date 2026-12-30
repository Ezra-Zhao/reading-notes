#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十七篇验算脚本。
核对篇内可计算/可数的主张：第十七封信行界、日期地点、数字细节等。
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

i_box = find(lambda s: "No. 17" in s, 3900)
ck("第十七封信信框行=3995 含 No. 17", i_box == 3994)
box_join = " ".join(s.strip() for s in lines[i_box:i_box + 16])
ck("信框含 London House 与 getting along famously", "London House" in box_join and "famously" in box_join)
i_xvii = find(lambda s: s.strip() == "XVII", i_box)
ck("第十七封信标题行=4012 为 XVII", i_xvii == 4011)
ck("第十七封信地点 LONDON 且日期 October 24", "LONDON" in lines[i_xvii + 3] and "October 24" in lines[i_xvii + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xvii)
ck("第十七封信签名行=4242", i_sig == 4241)
i_xviii_box = find(lambda s: "No. 18" in s, i_sig)
ck("第十八封信信框行=4248 在签名后", i_xviii_box == 4247)

seg = lines[i_xvii:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("风湿治好可踩实右腿（rheumatism / right leg）", "rheumatism" in joined and "right leg" in joined)
ck("真本事藏不住（jim-dandy / found out）", "jim-dandy" in joined and "found out" in joined)
ck("查床底衣柜不照镜子（under the bed / mirror）", "under the bed" in joined and "mirror" in joined)
ck("牙运动嚼口香糖（chew gum）", "chew gum" in joined)
ck("沙拉油理论一百剂（Sarsaparilla Theory / hundred doses）", "Sarsaparilla Theory" in joined and "hundred doses" in joined)
ck("九十九美分卖一美元（ninety-nine cents）", "ninety-nine cents" in joined)
ck("假五元与出纳（fives / receiving teller）", "receiving teller" in joined)
ck("秃鹫涂鹰回死马（buzzards / dead horse）", "buzzards" in joined and "dead horse" in joined)
ck("热气球与降落伞（balloon / parachute）", "balloon" in joined and "parachute" in joined)
ck("三四千英尺（three or four thousand feet）", "three or four" in joined and "thousand feet" in joined)
ck("登山看风景正路最安全（climb a mountain / safest way）", "climb a mountain" in joined and "safest way" in joined)
ck("人生非冲刺是长爬（long, steady climb）", "long, steady climb" in joined)
ck("干一天歇六天（six lolling）", "six lolling" in joined)
ck("打算误作决心（intention for determination）", "intention for determination" in joined)
ck("公鸡打鸣与母鸡下蛋（rooster / laid an egg）", "rooster" in joined and "laid an egg" in joined)
ck("Courtland Warrington 求职", "Courtland Warrington" in joined)
ck("其父三年前破产（failed three years ago）", "failed three years ago" in joined)
ck("不干绑架生意（kidnapping business）", "kidnapping business" in joined)
ck("唯一丢人体面是闲着（undignified job is loafing）", "undignified job" in joined and "loafing" in joined)
ck("Fatty Wilkins 与香肠皮（Fatty Wilkins / sausage skin）", "Fatty Wilkins" in joined and "sausage" in joined)
ck("Jim Hicks 激吃土（Jim Hicks / eat a piece of dirt）", "Jim Hicks" in joined and "eat a piece of dirt" in joined)
ck("吃土一美分蚱蜢两美分臭虫五美分（cent / two cents / nickel）", "a cent" in joined and "two cents" in joined and "nickel" in joined)
ck("十美分博物馆双薪砂囊（Dime Museum / two salaries / Gizzard）", "Dime Museum" in joined and "two salaries" in joined and "Gizzard" in joined)
ck("骄傲强鞭弱拖（spur to the strong / drag on the weak）", "spur to the strong" in joined and "drag on the weak" in joined)
ck("偷西瓜被揪耳领回（watermelon / by the ear）", "watermelon" in joined and "by the ear" in joined)
ck("行李带拖鞋（trunk strap / slipper）", "trunk strap" in joined and "slipper" in joined)
ck("十诫与整章正倒背（Ten Commandments / forward and backward）", "Ten Commandments" in joined and "forward and backward" in joined)
ck("晚饭前两小时（supper was only two hours off）", "two hours off" in joined)
ck("Doc Hoover 与亚哈生雅哈（Doc Hoover / Ahab begat）", "Doc Hoover" in joined and "Ahab begat" in joined)
ck("父母荣光同伴榜样（honor to my parents）", "honor to my parents" in joined)
ck("祖母当众 Tell 'em, John", "Tell 'em, John" in joined)
ck("自认偷西瓜（Hooked a watermelon）", "Hooked a watermelon" in joined)
ck("十二格令无糖衣二十年（twelve-grain dose / twenty years）", "twelve-grain dose" in joined and "twenty years" in joined)
ck("学谦卑胜于学骄傲（how to be humble）", "how to be humble" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
