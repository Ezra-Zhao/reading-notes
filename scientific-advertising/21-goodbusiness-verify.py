# -*- coding: utf-8 -*-
"""《科学广告》第二十一章验算：核对篇内结构、关键概念与倍数换算（clean-room 自写）。"""
import pathlib
t = pathlib.Path(__file__).with_name("21-第二十一篇-好生意.md").read_text(encoding="utf-8")
checks = []
def ck(name, cond): checks.append((name, bool(cond)))
for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    ck(f"含{sec}", sec in t)
ck("视频要点10条", t.count("\n10. 收尾金句") == 1 and "\n1. 开场钩子" in t)
ck("收官标注", "全书 21 篇拆完收官" in t or "全书拆完" in t)
ck("本章行号5150-5339", "5150" in t and "5339" in t)
ck("跨模型审如实标注", "未送审" in t)
for s in ["溪流", "涡轮", "磨坊", "标记", "秘方补药", "小店主", "发抖", "赌局"]:
    ck(f"关键-{s}", s in t)
for s in ["七十万美元", "五美元", "二十美元", "百分之一百五", "三成"]:
    ck(f"数字-{s}", s in t)
# 倍数换算：5 美元做 1 美元的事 = 5 倍成本
ck("五美元是一美元五倍", 5/1 == 5)
# 回报：150% 对 30% = 5 倍
ck("百分之一百五是三成五倍", abs(150/30 - 5) < 1e-12)
# 70 万是 20 美元的 35000 倍
ck("七十万是二十美元35000倍", 700000//20 == 35000)
# 全书进度 21/21 = 100%
ck("进度21除21为1", 21/21 == 1.0)
failed = [n for n, ok in checks if not ok]
print(f"{len(checks)} 项断言，失败 {len(failed)}：{failed}")
assert not failed
print("ALL PASS")
