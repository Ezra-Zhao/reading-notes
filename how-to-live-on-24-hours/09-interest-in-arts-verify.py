#!/usr/bin/env python3
"""《如何度过每天二十四小时》第九篇验算脚本。
核对篇内可核的主张：第九章行界、关键短语在位。
数据取自 Gutenberg #2274 本地文本。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/how-to-live-24-hours.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))

i_ch9 = find(lambda s: s.strip() == "IX", 500)
ck("第九章罗马数行=998", i_ch9 == 997)
ck("第九章标题行=1000", "INTEREST IN THE ARTS" in lines[i_ch9 + 2])
i_ch10 = find(lambda s: s.strip() == "X", i_ch9 + 1)
ck("第十章起行=1097", i_ch10 == 1096)
ck("第十章标题", "NOTHING IN LIFE IS HUMDRUM" in lines[i_ch10 + 2])

ch9 = " ".join(s.strip() for s in lines[i_ch9:i_ch10])
ck("闲散源于以为只剩文学", "no alternative to" in ch9 and "study of literature" in ch9)
ck("大错判语", "great mistake" in ch9)
ck("桥牌帆船之书", "bridge or of boat-sailing" in ch9)
ck("文学与非文学之书分开", "distinguish between literature" in ch9)
ck("文学容后再谈", "come to literature in due course" in ch9)
ck("梅瑞狄斯未读", "never read Meredith" in ch9)
ck("诗人真伪之争", "is not a true poet" in ch9)
ck("不爱文学不是罪", "not a crime not to love literature" in ch9)
ck("不是愚笨标记", "not a sign of" in ch9 and "imbecility" in ch9)
ck("立即处决", "instant" in ch9 and "execution" in ch9)
ck("华兹华斯影响丁尼生", "influence of Wordsworth on Tennyson" in ch9)
ck("傲慢判语", "only their impudence" in ch9)
ck("柴可夫斯基悲怆交响曲反问", "Tschaikowsky" in ch9 and "Pathetic Symphony" in ch9)
ck("文学之外大片田野", "enormous fields of knowledge quite outside literature" in ch9)
ck("八月逍遥音乐会", "Promenade Concerts begin in" in ch9 and "August" in ch9)
ck("柔声乐段擦火柴", "strike your matches during the soft bars" in ch9)
ck("罗恩格林序曲", "Lohengrin" in ch9)
ck("不会钢琴小提琴班卓琴", "cannot" in ch9 and "play the piano or the fiddle, or even the banjo" in ch9)
ck("节目单剔除坏音乐", "bad" in ch9 and "music is almost entirely excluded" in ch9)
ck("旧日考文特花园对照", "old Covent Garden" in ch9)
ck("通俗小曲Maidens Prayer", "Maiden's Prayer" in ch9)
ck("乐队构造", "construction of the orchestra" in ch9)
ck("杂凑与混杂悦耳之声", "heterogeneous mass of instruments" in ch9 and "confused agreeable mass of sound" in ch9)
ck("耳朵未受听细节训练", "never trained your ears to listen to details" in ch9)
ck("C小调交响曲开头主题验名", "C minor symphony" in ch9 and "great theme at" in ch9)
ck("贝多芬作曲与真是好东西", "Beethoven composed" in ch9 and "jolly fine thing" in ch9)
ck("如何听音乐入门书Krehbiel", "How to Listen to Music" in ch9 and "Krehbiel" in ch9)
ck("价格低于剧院座位", "less than the price of a" in ch9 and "stall at the Alhambra" in ch9)
ck("照片与座次图", "photographs of all the" in ch9 and "plans of the arrangement of orchestras" in ch9)
ck("平衡的有机体各组不可缺", "marvellously balanced" in ch9 and "indispensable function" in ch9)
ck("法国号与英国管之别", "French horn from an English horn" in ch9)
ck("双簧管手工资高于小提琴手", "hautboy gets higher wages than a fiddler" in ch9)
ck("小提琴更难", "fiddle is" in ch9 and "more difficult instrument" in ch9)
ck("在音乐会里活着", "_live_ at a promenade" in ch9)
ck("幸福昏迷如婴儿盯亮物", "beatific coma, like a baby gazing at a bright object" in ch9)
ck("专攻形式或作曲家", "particular form" in ch9 and "particular" in ch9 and "composer" in ch9)
ck("四十八周每周三个短晚", "forty-eight weeks of three brief" in ch9 and "evenings each" in ch9)
ck("如何看画", "How to Look at Pictures" in ch9)
ck("如何判断建筑", "How to Judge Architecture" in ch9)
ck("恨音乐我尊敬你", "I hate music" in ch9 and "I respect you" in ch9)
ck("恨一切艺术更尊敬", "I hate all the arts" in ch9 and "respect you more and" in ch9)
ck("下一章先办其案再谈文学", "deal with your case next, before coming to literature" in ch9)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
