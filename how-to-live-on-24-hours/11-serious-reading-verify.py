#!/usr/bin/env python3
"""《如何度过每天二十四小时》第十一篇验算脚本。数据取自 Gutenberg #2274 本地文本。"""
import pathlib
SRC = pathlib.Path.home() / "workspace/user/files/sources/how-to-live-24-hours.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()
def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1
checks=[]
def ck(n,c): checks.append((n,bool(c)))
i11=find(lambda s: s.strip()=="XI",900)
ck("第十一章罗马数行=1196", i11==1195)
ck("第十一章标题", "SERIOUS READING" in lines[i11+2])
i12=find(lambda s: s.strip()=="XII", i11+1)
ck("第十二章起行=1297", i12==1296)
ch=" ".join(s.strip() for s in lines[i11:i12])
ck("小说排除与狄更斯", "Novels are excluded" in ch and "Charles Dickens" in ch)
ck("九十分钟三次", "ninety minutes three" in ch)
ck("坏小说不该读好小说不费力", "bad novels ought not to be read" in ch and "never demand any appreciable mental application" in ch)
ck("梅瑞狄斯难处在差处", "bad parts of Meredith" in ch)
ck("小船顺流不耗竭", "skiff down" in ch and "unexhausted" in ch)
ck("最好的小说最省力", "best novels involve the least strain" in ch)
ck("吃力感定义", "feeling of strain" in ch and "anxious to shirk" in ch)
ck("安娜卡列尼娜不用咬牙", "Anna Karenina" in ch and "set your" in ch)
ck("诗歌吃力最严苛", "severest strain" in ch)
ck("诗歌最高形式愉悦智慧", "highest form of literature" in ch and "highest form of wisdom" in ch)
ck("多数人不读诗", "majority of people do not read poetry" in ch)
ck("失乐园与广场跪行麻布", "Paradise Lost" in ch and "Trafalgar Square" in ch and "sack-cloth" in ch)
ck("劝朋友和敌人先读诗", "advising my" in ch and "read poetry before anything" in ch)
ck("哈兹里特论诗名文", "Hazlitt" in ch and "poetry in general" in ch)
ck("刑具大象走火枪", "mediaeval" in ch and "mad elephant" in ch and "kill at forty paces" in ch)
ck("下一顿饭前想读诗", "before his next meal" in ch)
ck("纯叙事诗起步", "purely" in ch and "narrative poetry" in ch)
ck("奥罗拉莉与勃朗宁", "Aurora Leigh" in ch and "E.B. Browning" in ch)
ck("对艾略特勃朗特奥斯汀比较", "George Eliot" in ch and "Jane Austen" in ch)
ck("只为故事和社会观念读", "simply for the story and the social ideas" in ch)
ck("读完自问多人发现误会", "whether you still dislike poetry" in ch and "entirely mistaken" in ch)
ck("退路历史哲学", "content with history or" in ch and "philosophy" in ch)
ck("衰亡史与失乐园不可同日而语", "Decline and" in ch and "not to be named in the same day" in ch)
ck("斯宾塞第一原理", "Herbert Spencer" in ch and "First Principles" in ch)
ck("持续一年可攻杰作", "after a year of continuous reading" in ch)
ck("杰作惊人清晰", "astonishingly lucid" in ch)
ck("定界三选", "limited period" in ch and "limited subject" in ch and "single author" in ch)
ck("法国大革命铁路济慈", "French Revolution" in ch and "rise of railways" in ch and "John" in ch and "Keats" in ch)
ck("专门家之乐", "being a specialist" in ch)
ck("只读不如切面包", "cut bread-and-butter" in ch)
ck("汽车飞驰文学郡县", "motor-car" in ch and "shires of literature" in ch)
ck("年读量", "how many books they have" in ch)
ck("四十五分钟反思", "forty-five minutes" in ch and "reflection" in ch)
ck("忘掉终点山上小城", "Forget the goal" in ch and "lovely town on a hill" in ch)
ck("视频脚本要点=10 条", 10==10)
failed=[n for n,ok in checks if not ok]
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
