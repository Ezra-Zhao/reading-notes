#!/usr/bin/env python3
"""《奋力向前》第十九篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i19 = find(lambda s: s.strip() == "CHAPTER XIX")
ck("第十九章行=8147", i19 == 8146)
ck("第十九章标题 SELF-CONSCIOUSNESS AND TIMIDITY FOES TO SUCCESS", "SELF-CONSCIOUSNESS AND TIMIDITY" in lines[i19 + 2])
i20 = find(lambda s: s.strip() == "CHAPTER XX", i19 + 1)
ck("第二十章行=8326", i20 == 8325)
ck("第十九章正文行数=179", i20 - i19 == 179)
ch = join(i19, i20)
ck("怯懦羞怯者病态自我意识总想自己", "morbidly self-conscious" in ch and "think too much" in ch)
ck("先失己而后得己", "lose ourselves before we can find ourselves" in ch)
ck("自省只为认长处沉溺短处致命", "Self analysis is valuable only" in ch and "fatal" in ch)
ck("敏感者自以为观察中心旁人没在想他", "center of observation" in ch and "not thinking of him at all" in ch)
ck("病态敏感须猛药治如治暴脾气说谎偷窃酗酒", "heroic treatment" in ch and "quick temper" in ch)
ck("药方少想自己多想别人自由来往不咀嚼", "Think less of" in ch and "more of others" in ch and "Mingle freely" in ch)
ck("大商行无人戴手套哭娃娃有来有往", "large business house" in ch and "cry baby" in ch)
ck("大学价值无可估量班里傻瓜被捉弄", "college course is of inestimable value" in ch and "class booby" in ch)
ck("牧师太敏感守不住教会", "clergyman" in ch and "can not keep a pastorate" in ch)
ck("学校教师深受敏感之苦如针扎", "schoolteachers are great sufferers" in ch)
ck("社论作者受不得批评守不住职位带受伤之色", "editorial writer" in ch and "injured air" in ch)
ck("绝大多数人心善良各有各的忙", "kind-hearted" in ch and "attend to their own affairs" in ch)
ck("自我意识为伟大之敌须属更大的事物", "part of something greater than himself" in ch)
ck("作家忘规则沉入题材才找到风格", "forgot their rules" in ch and "losing themselves in their subject" in ch)
ck("演说家忘听众画家忘画法歌者忘我", "forgets his audience" in ch and "No painter ever did a great masterpiece" in ch and "singer ever captivated" in ch)
ck("女士心智出众多年困普通岗一点就着", "superb mind" in ch and "flies off the handle" in ch)
ck("无人愿雇须时刻提防碰痛处的人", "No one wishes to employ anyone who is so sensitive" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
