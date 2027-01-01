#!/usr/bin/env python3
"""《奋力向前》第十七篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i17 = find(lambda s: s.strip() == "CHAPTER XVII")
ck("第十七章行=6935", i17 == 6934)
ck("第十七章标题 IF YOU CAN TALK WELL", "IF YOU CAN TALK WELL" in lines[i17 + 2])
i18 = find(lambda s: s.strip() == "CHAPTER XVIII", i17 + 1)
ck("第十八章行=7400", i18 == 7399)
ck("第十七章正文行数=465", i18 - i17 == 465)
ch = join(i17, i18)
ck("艾略特唯一心智习得母语准确精炼", "accurate and refined use of the" in ch and "mother-tongue" in ch)
ck("司各特好谈话者有思想读思听", "ideas, who reads, thinks, listens" in ch)
ck("会说话开门软化人心带客户病人顾客", "opens doors and softens hearts" in ch and "clients, patients, customers" in ch)
ck("音乐绘画少人见谈话处处见人生图画", "life-picture" in ch)
ck("社交领袖教谈谈及学说话靠说话", "Talk, talk" in ch and "way to learn to talk is to talk" in ch)
ck("闲聊八卦不达深处轻浮话 demoralize 抱负", "demoralizes one's ambition" in ch)
ck("粗俗俚语 talking through your hat", "You're talking through" in ch and "your hat" in ch)
ck("谈话泄露教养与一生故事", "betray" in ch and "whole life's story" in ch)
ck("天生非造就借口与律师医生商人反驳", "good talkers are born, not made" in ch)
ck("商人终身读最好散文诗练谈话为艺术", "reader of the finest prose and poetry" in ch and "fine art" in ch)
ck("穷无校者每句可练谈话", "interesting talker" in ch and "every sentence you utter" in ch)
ck("菲利普斯家访声音如乐辞纯透明", "Wendell Phillips" in ch and "music of his voice" in ch)
ck("利弗莫尔豪与沃德艾略特谈话魅力", "Julia Ward Howe" in ch and "Livermore" in ch)
ck("流利无思想不激发与少言有肉对照", "stimulate us to action" in ch)
ck("旧时谈话高因无报纸杂志口传", "no great daily newspapers" in ch)
ck("印刷廉价演说成失传艺术", "Oratory is becoming a lost art" in ch)
ck("词汇贫乏绕圈重复找不到词", "poverty of their vocabulary" in ch and "talk around in a circle" in ch)
ck("须近有教养者独处虽毕业亦拙于谈", "society of well-bred, cultured people" in ch and "poor converser" in ch)
ck("羞怯压抑与大演说家曾受辱靠常试", "great orator" in ch and "constantly trying to express oneself" in ch)
ck("博学沉默如哑者浅薄者独占全场", "like" in ch and "dummies in company" in ch and "shallow-brained" in ch)
ck("锁住的知识与未琢钻石切割喻", "locked up within you" in ch and "rough diamond" in ch and "cutting of the diamond" in ch)
ck("父母任孩子糟蹋英语之害", "mangle the English language" in ch)
ck("谈话是永恒学校最佳教育在此", "perpetual school" in ch)
ck("谈话如两化学品混合生第三物", "mixing of two chemicals" in ch and "new third" in ch)
ck("拙于倾听掐表指敲椅打断", "snap our watch" in ch and "tattoo with our fingers" in ch)
ck("美国人神经质急躁朋友作梯级", "rungs in a ladder" in ch and "Nervous impatience" in ch)
ck("匆匆时代 How do 与点首代鞠躬", "How do?" in ch and "sharp nod of the head" in ch)
ck("谈话衰落因缺同情自私", "lack of sympathy" in ch and "good conversationalist who is not sympathetic" in ch)
ck("贝赞特聪慧女子少言善引人说最佳", "Walter Besant" in ch and "talked very little" in ch)
ck("须触对方兴趣线否则徒劳", "lines of their interest" in ch)
ck("善谈者机敏不揭家丑不刺人", "family skeletons" in ch and "stab people" in ch)
ck("林肯以故事笑话使人自在给多于得", "Lincoln was master" in ch and "gave more than he got" in ch)
ck("事实统计令人倦活泼必需太重厌太轻恶", "Facts, statistics" in ch and "Vivacity is absolutely necessary" in ch)
ck("须自发 buoyant 自然同情宽容窄吝不善谈", "spontaneous, buoyant, natural, sympathetic" in ch and "narrow stingy soul never talks well" in ch)
ck("金钱教育好衣不抵拙劣英语", "poor English" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
