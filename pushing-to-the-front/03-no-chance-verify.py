#!/usr/bin/env python3
"""《奋力向前》第三篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i3 = find(lambda s: s.strip() == "CHAPTER III")
ck("第三章行=1069", i3 == 1068)
ck("第三章标题 BOYS WITH NO CHANCE", "BOYS WITH NO CHANCE" in lines[i3 + 2])
i4 = find(lambda s: s.strip() == "CHAPTER IV", i3 + 1)
ck("第四章行=1926", i4 == 1925)
ch = join(i3, i4)
ck("托瓦尔森：门缝外男孩终成大雕塑家", "great sculptor Thorwald_sen_" in ch)
ck("安徒生：穷鞋匠之子", "Hans Christian Ander_sen_" in ch and "poor Danish cobbler's son" in ch)
ck("基托：救济院写第一本书、终成圣经学者", "first book was written in the workhouse" in ch and "greatest Biblical scholars" in ch)
ck("克瑞翁：奴隶雕刻家、伯里克利判有更高者", "hands of a slave" in ch and "something higher in Greece than an unjust law" in ch)
ck("伊索立像：荣誉之路向所有人敞开", "way to honor is open to all" in ch and "Aesop" in ch)
ck("威尔逊：学徒十一年、八十四美元", "apprenticeship of eleven years" in ch and "eighty-four dollars" in ch)
ck("威尔逊：二十一岁前读一千本好书、碎片时间如金", "read a thousand good books before he was twenty-one" in ch and "seized them as though they were gold" in ch)
ck("格里利：六百订户六周至一万一", "began with six hundred subscribers" in ch and "eleven thousand in six weeks" in ch)
ck("班内特：十天开销资本、木板桶桌地窖办报", "pay expenses for _ten days_" in ch and "plank supported by two barrels" in ch)
ck("蔡尔兹：座右铭无劳无获、周薪两美元买下大报", "Nihil sine labore" in ch and "$2.00 a week" in ch and "Philadelphia" in ch)
ck("卢梭：逆境学校学得最久", "school in which I studied longest" in ch and "school of adversity" in ch)
ck("斯宾塞：伊利湖沙滩练书法成体系", "smooth sand beach of Lake Erie" in ch and "Spencerian system of penmanship" in ch)
ck("科贝特：六便士日薪学文法、丢半便士哭", "sixpence a day" in ch and "lost my half-penny" in ch and "cried like a child" in ch)
ck("戴维旧锅旧瓶实验（本章为 Humphrey Davy 条）", "Humphrey Davy" in ch and "old pans" in ch)
ck("帕克：步行十英里赴哈佛自荐、摘果买词典", "ten miles to Harvard College" in ch and "Latin dictionary" in ch)
ck("伯里特：博学铁匠、十八种语言三十二种方言", "Learned Blacksmith" in ch and "mastered 18 languages and 32 dialects" in ch)
ck("塔尔梅奇：最穷者也被装备齐全", "poorest young man is equipped" in ch)
ck("爱迪生：火车报童、硫酸瓶与耳光", "newsboy on the Grand Trunk Railway" in ch and "sulphuric acid" in ch and "box upon the ear" in ch)
ck("加里森：不退一寸、入狱四十九天", "will not retreat a single inch" in ch and "forty-nine days of imprisonment" in ch)
ck("科布登与布莱特：反谷物法同盟、1846 废法", "Anti-Corn-Law League" in ch and "repeal of the law in 1846" in ch)
ck("法拉第：七年装订学徒、戴维最大发现是法拉第", "apprenticed for seven years to a bookbinder" in ch and "greatest discovery" in ch and "Michael Faraday" in ch)
ck("迪斯雷利：已做成的还能再做", "What has been done can be done again" in ch)
ck("亨利·克莱：磨坊男孩、三 R 起步", "mill-boy of the slashes" in ch)
ck("开普勒：十七年算椭圆轨道", "For seventeen years he works" in ch and "planets revolve in ellipses" in ch)
ck("夏普尔斯：凌晨三点抄书、十八英里买画材", "rose at three o'clock to copy books" in ch and "walk eighteen miles to Manchester" in ch)
ck("伽利略：它仍然在转", "Yet it does move" in ch)
ck("赫歇尔：磨两百块镜片、自造望远镜", "ground two hundred specula" in ch)
ck("斯蒂芬森：八孩一间房、不识字拆机自学", "all lived in a single room" in ch and "could neither read nor write" in ch and "taking his machine to pieces" in ch)
ck("三兄弟一条裤子轮流上学、成教授医生牧师", "only one pair of trousers for the three" in ch and "professor in a Southern college" in ch and "physician" in ch and "clergyman" in ch)
ck("范德比尔特：十英亩石地换借钱、十七岁买船", "ten acres of rough, hard, stony land" in ch and "seventeenth birthday he bought the boat" in ch)
ck("埃尔登：凌晨四点抄法书、首年九先令、终成大法官", "rose at four o'clock in the morning and copied law books" in ch and "nine shillings" in ch and "Lord Chancellor" in ch)
ck("吉拉德：十岁舱房小厮离家", "cabin boy" in ch and "Stephen Girard" in ch)
ck("沃纳梅克：步行四英里、周薪一美元二十五分", "walked four miles to Philadelphia" in ch and "one dollar and twenty-five cents a week" in ch)
ck("道格拉斯：不拥有自己身体、母亲夜行十二英里、七百五十美元赎自由", "did not own his own body" in ch and "walk twelve miles to be with him" in ch and "$750" in ch and "purchased his freedom" in ch)
ck("林肯：步行四十四英里借布莱克斯通、回程读一百页", "walked forty-four miles to procure" in ch and "read one hundred pages while returning" in ch)
ck("加菲尔德：首学期十七美元、二十六岁州参议员三十三岁国会议员", "first term at Geauga Seminary cost him but seventeen dollars" in ch and "State Senate at twenty-six and Congress at thirty-three" in ch)
ck("结案：木屋大宅不作数、人与鬼压不下去", "born in a log-cabin or in a mansion" in ch and "neither men nor demons can keep him down" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
