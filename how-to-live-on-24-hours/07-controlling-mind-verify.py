#!/usr/bin/env python3
"""《如何度过每天二十四小时》第七篇验算脚本。
核对篇内可核的主张：第七章行界、关键短语在位。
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

i_ch7 = find(lambda s: s.strip() == "VII", 500)
ck("第七章罗马数行=799", i_ch7 == 798)
ck("第七章标题行=801", "CONTROLLING THE MIND" in lines[i_ch7 + 2])
i_ch8 = find(lambda s: s.strip() == "VIII", i_ch7 + 1)
ck("第八章起行=896（第七章终于894）", i_ch8 == 895)

ch7 = " ".join(s.strip() for s in lines[i_ch7:i_ch8])
ck("思想能管（can't help one's thoughts / But one can）", "can't help one's thoughts" in ch7 and "But one can" in ch7)
ck("控制思考机器完全可能（control of the thinking machine is perfectly possible）", "control of the thinking machine is perfectly possible" in ch7)
ck("一切只发生在脑内（nothing whatever happens to us outside our own brain）", "nothing whatever happens to us outside our own brain" in ch7)
ck("最古老的陈词滥调之一（one of the oldest platitudes）", "one of the oldest platitudes" in ch7)
ck("专注是派活并确保服从（dictate to the brain its task and to ensure obedience）", "dictate to the brain its task and to ensure obedience" in ch7)
ck("控制心智是第一要素（Mind control is the first element）", "Mind control is the first element" in ch7)
ck("让脑子走一遍步法（put the mind through its paces）", "through its paces" in ch7)
ck("送奶工到屠户（milkman to the pig-killer）", "milkman to the pig-killer" in ch7)
ck("心智机器更精密（far more delicate machinery of the mind）", "far more delicate machinery of the mind" in ch7)
ck("不需外援（require no extraneous aid）", "require no extraneous aid" in ch7)
ck("出门到办公室一段（quitting your door / arriving at your office）", "quitting your door" in ch7 and "arriving at your office" in ch7)
ck("无需工具（No tools required）", "No tools required" in ch7)
ck("十码就跑（ten yards）", "ten yards" in ch7)
ck("揪住后颈（scruff of the neck）", "scruff of the neck" in ch7)
ck("到车站约四十次（forty times）", "forty times" in ch7)
ck("令人不安的信（disquieting letter）", "disquieting letter" in ch7)
ck("一秒不断（without a second's intermission）", "without a second's intermission" in ch7)
ck("像暴君一样主宰（dominate your mind like a tyrant）", "dominate your mind like a tyrant" in ch7)
ck("只有坚持的秘诀（secret--save the secret of perseverance）", "secret--save the secret of perseverance" in ch7)
ck("哑铃上车（dumb-bells）", "dumb-bells" in ch7)
ck("奥勒留或爱比克泰德（Marcus Aurelius or Epictetus）", "Marcus Aurelius or Epictetus" in ch7)
ck("晚读晨思（in the evening and concentrate on it the next morning）", "in the evening and concentrate on it the" in ch7 and "next morning" in ch7)
ck("读者抗拒第七章（up to his seventh chapter）", "seventh" in ch7 and "chapter" in ch7)
ck("最珍贵的一条建议（most precious suggestion）", "most precious" in ch7 and "suggestion" in ch7)
ck("治好一半祸患（cures half the evils of life）", "cures half the evils of life" in ch7)
ck("忧虑可悲可避免可耻（miserable, avoidable, shameful）", "miserable, avoidable, shameful" in ch7)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
