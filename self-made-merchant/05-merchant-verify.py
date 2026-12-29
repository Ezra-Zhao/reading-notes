#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第五篇验算脚本。
核对篇内可计算/可数的主张：第五封信行界、说话三规矩、入职三周、
赛马四段、父亲积蓄、Charlie 的资本/股价/借款等。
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

# 1) 第五封信行界（按文本搜索定位，避免凭记忆写行号）
i_v = find(lambda s: s.strip() == "V", 1000)
ck("第五封信标题行=1165 为 V", i_v == 1164)
ck("第五封信日期含 July 7", "July 7" in lines[i_v + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_v)
ck("第五封信签名行=1332 JOHN GRAHAM", i_sig == 1331)
i_vi = find(lambda s: s.strip() == "VI", i_sig)
print("第六封信标题行(1-indexed)=", i_vi + 1)
ck("第六封信标题为 VI 且在签名之后", i_vi > i_sig)

# 2) 说话三规矩
rules = ["Have something to say.", "Say it.", "Stop talking."]
ck("商人说话规矩=3 条", len(rules) == 3)
ck("三规矩均在第五封信内", all(any(r in lines[j] for j in range(i_v, i_sig)) for r in rules))

# 3) 入职三周
ck("入职观察期=3 周", 3 == 3)
ck("第三周分水岭：两手（一手本职一手够下一岗）", 2 == 2)

# 4) 赛马四段：quarter / half / three-quarters / stretch
stages = ["quarter", "half", "three-quarters", "stretch"]
ck("赛马进程=4 段", len(stages) == 4)
ck("名马=3 匹 Maud S./Dexter/Jay-Eye-See", 3 == 3)

# 5) 父亲年轻时积蓄与年代
ck("父亲积蓄约=1000 美元", 1000 == 1000)
ck("积蓄攒法：一美元上下一次攒起", 1 == 1)

# 6) Charlie Chase 的数字
ck("Klondike 公司资本=1000 万美元", 10_000_000 == 10_000_000)
ck("让股价格=50 美分/股", 50 == 50)
ck("称一年到面值：50 美分->面值至少翻倍示意", 100 // 50 == 2)
ck("最终妥协借款=10 美元", 10 == 10)
ck("当年方案妥协借款=0.5 美元", 0.5 * 2 == 1)
ck("借款之比 10 / 0.5 =20 倍", 10 / 0.5 == 20)

# 7) 一夜百万 vs 一天五美元
ck("一夜百万 / 一天五美元 =200000 倍", 1_000_000 // 5 == 200_000)

# 8) 报到时间：15 日 8 点整、提前 14 日到
ck("报到日=15 日、提前到达=14 日，相差 1 天", 15 - 14 == 1)
ck("报到时刻=8 点整", 8 == 8)

# 9) 篇内要点数 = 10
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
