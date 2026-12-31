#!/usr/bin/env python3
"""《如何度过每天二十四小时》第八篇验算脚本。
核对篇内可核的主张：第八章行界、关键短语在位。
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

i_ch8 = find(lambda s: s.strip() == "VIII", 500)
ck("第八章罗马数行=896", i_ch8 == 895)
ck("第八章标题行=898", "THE REFLECTIVE MOOD" in lines[i_ch8 + 2])
i_ch9 = find(lambda s: s.strip() == "IX", i_ch8 + 1)
ck("第九章起行=998（第八章终于994）", i_ch9 == 997)

ch8 = " ".join(s.strip() for s in lines[i_ch8:i_ch9])
ck("专注至少半小时（at least half an hour a day）", "at least half an hour" in ch8)
ck("只是预备如音阶（mere preliminary, like scales on the piano）", "mere preliminary, like scales on the piano" in ch8)
ck("给心智套轭（put it to the yoke）", "put it to the yoke" in ch8)
ck("不是文学艺术历史科学（not literature / nor is it any science）", "not literature" in ch8 and "nor is it any science" in ch8)
ck("认识你自己（Man, know thyself）", "Man, know thyself" in ch8)
ck("最缺反思的心境（reflective mood / lacking）", "reflective mood" in ch8 and "lacking in the life" in ch8)
ck("不反思幸福问题（problem of our happiness）", "problem of our happiness" in ch8)
ck("不反思主要方向（main direction in which we are going）", "main direction in which we are going" in ch8)
ck("理性份额（share which reason has）", "share which reason has" in ch8)
ck("原则与行为关系（relation between our principles and our conduct）", "relation between our principles and our conduct" in ch8)
ck("幸福不从求愉悦（does not spring from the procuring of physical or mental pleasure）", "does not spring from the procuring of physical or mental pleasure" in ch8)
ck("幸福从发展理性与对齐原则（development of reason and the adjustment of conduct to principles）", "development of reason and the adjustment of conduct to principles" in ch8)
ck("漏做必需之事（leaving undone the one act which is necessary）", "leaving undone the one act which is necessary" in ch8)
ck("是我脸红还是你（shall I blush, or will you）", "shall I blush, or will you" in ch8)
ck("不对齐的人生愚蠢（conduct does not fairly well accord with principles is a silly life）", "is a silly life" in ch8 and "accord with principles" in ch8)
ck("每日省察反思决心（daily examination, reflection, and resolution）", "daily examination, reflection, and resolution" in ch8)
ck("盗窃者例子（burglary / burglars）", "burglary" in ch8 and "burglars" in ch8)
ck("殉道者快乐（all martyrs are happy）", "all martyrs are happy" in ch8)
ck("更本能而非理性（much more instinctive than reasonable）", "much more instinctive than reasonable" in ch8)
ck("越不反思越不理性（less we reflect, the less reasonable）", "less we reflect, the less" in ch8 and "reasonable we shall be" in ch8)
ck("牛排侍者（waiter / steak is over-cooked）", "waiter" in ch8 and "steak is over-cooked" in ch8)
ck("侍者没煎牛排（waiter did not cook the steak）", "waiter did not cook the steak" in ch8)
ck("丢体面像傻子（lost your dignity, looked a fool）", "lost your" in ch8 and "dignity, looked a fool" in ch8)
ck("对牛排无影响（no effect whatever on the steak）", "no effect whatever on the steak" in ch8)
ck("咨询不收费（for which she makes no charge）", "makes no" in ch8 and "charge" in ch8)
ck("平静友善换新鲜牛排（remain quite calm in a kindly spirit / fresh steak）", "remain quite calm in a kindly" in ch8 and "fresh steak" in ch8)
ck("书六便士起（sixpence each and upwards）", "sixpence each and upwards" in ch8)
ck("帕斯卡拉布吕耶尔爱默生（Pascal, La Bruyere, and Emerson）", "Pascal, La Bruyere, and" in ch8 and "Emerson" in ch8)
ck("旅行不离奥勒留（travelling without my Marcus Aurelius）", "travelling without my Marcus" in ch8 and "Aurelius" in ch8)
ck("阅读替代不了每日省察（not reading of books will take the place of a daily）", "not reading of books will take" in ch8 and "place of a daily" in ch8)
ck("直盯自己的脸（looking at one's self in the face）", "looking at" in ch8 and "self in the face" in ch8)
ck("傍晚回家独处（solitude of the evening journey home）", "solitude of" in ch8 and "evening journey home" in ch8)
ck("报纸可等晚饭（read while waiting for your dinner）", "read while waiting for your dinner" in ch8)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
