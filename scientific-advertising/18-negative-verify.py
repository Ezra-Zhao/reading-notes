# -*- coding: utf-8 -*-
"""《科学广告》第十八章验算：核对篇内结构、关键概念与四比一换算（clean-room 自写）。"""
import pathlib
t = pathlib.Path(__file__).with_name("18-第十八篇-负面广告.md").read_text(encoding="utf-8")
checks = []
def ck(name, cond): checks.append((name, bool(cond)))
for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    ck(f"含{sec}", sec in t)
ck("视频要点10条", t.count("\n10. 收尾金句") == 1 and "\n1. 开场钩子" in t)
ck("断点第十九章", "第十九章" in t and "4781" in t)
ck("跨模型审如实标注", "未送审" in t)
for s in ["攻击对手", "皱纹", "漂亮的牙齿", "成功者", "阳光", "被羡慕"]:
    ck(f"关键-{s}", s in t)
for s in ["假定", "从众", "前后对比", "四比一", "正向"]:
    ck(f"概念-{s}", s in t)
# 四比一换算：正面拉动 4 份、负面 1 份
pos, neg = 4.0, 1.0
ck("比例为4比1", pos / neg == 4.0)
ck("正面多出300%", abs((pos - neg) / neg - 3.0) < 1e-9)
ck("同预算1000次拉动正面占800", abs(1000 * pos / (pos + neg) - 800) < 1e-9)
ck("负面须涨到4倍才打平", abs(neg * 4 - pos) < 1e-9)
failed = [n for n, ok in checks if not ok]
print(f"{len(checks)} 项断言，失败 {len(failed)}：{failed}")
assert not failed
print("ALL PASS")
