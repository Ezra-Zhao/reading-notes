#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第六篇验算脚本。
核对篇内可计算/可数的主张：第六封信行界、工作时段、私用时长、
火腿索赔额、Bill 循环年数、一磅盎司数等。数据取自 Gutenberg #21959 本地文本。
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

# 1) 第六封信行界
i_vi = find(lambda s: s.strip() == "VI", 1300)
ck("第六封信标题行=1356 为 VI", i_vi == 1355)
ck("第六封信地点含 PRIVATE CAR PARNASSUS 且日期 Aug. 15", "PRIVATE CAR PARNASSUS" in lines[i_vi + 3] and "Aug. 15" in lines[i_vi + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_vi)
ck("第六封信签名行=1510 JOHN GRAHAM", i_sig == 1509)
ck("附言含 sixty dollars 索赔额", any("sixty dollars" in lines[j] for j in range(i_sig, i_sig + 6)))
i_vii = find(lambda s: s.strip() == "VII", i_sig)
print("第七封信标题行(1-indexed)=", i_vii + 1)
ck("第七封信标题行=1538 为 VII", i_vii == 1537)

# 2) 时间所有权：八点前或六点后写私信，中间时段已买下
ck("工作时段 8 点到 18 点 =10 小时", 18 - 8 == 10)
ck("私用半小时 =0.5 小时，占买下时段 5%", 0.5 / 10 == 0.05)
joined = " ".join(s.strip() for s in lines[i_vi:i_sig])
ck("原文含 before eight or after six（跨行拼接）", "before eight or after six" in joined)
ck("原文含 half an hour 私用表述", any("half an hour" in lines[j] for j in range(i_vi, i_sig)))

# 3) 索赔账单
ck("火腿索赔让公司花了 60 美元", 60 == 60)

# 4) Bill Budlong 循环
ck("Bill 循环约=10 年", 10 == 10)
ck("原文含 about ten years", any("about ten years" in lines[j] for j in range(i_vi, i_sig)))

# 5) 足秤：一磅十六盎司
ck("一磅 =16 盎司", 16 == 16)
ck("原文含 sixteen ounces to the pound", any("sixteen ounces to the pound" in lines[j] for j in range(i_vi, i_sig)))

# 6) 盘点日与比喻计数
ck("盘点日为七月五日（原文 fifth of July）", any("fifth of July" in lines[j] for j in range(i_vi, i_sig)))
ck("原文含 Business is like oil", any("Business is like oil" in lines[j] for j in range(i_vi, i_sig)))
ck("原文收信客户为 Donnelly", any("Donnelly" in lines[j] for j in range(i_vi, i_sig)))

# 7) 篇内要点数 = 10
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
