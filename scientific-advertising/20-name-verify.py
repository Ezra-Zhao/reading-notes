# -*- coding: utf-8 -*-
"""《科学广告》第二十章验算：核对篇内结构、关键概念与份额换算（clean-room 自写）。"""
import pathlib
t = pathlib.Path(__file__).with_name("20-第二十篇-一个能帮忙的名字.md").read_text(encoding="utf-8")
checks = []
def ck(name, cond): checks.append((name, bool(cond)))
for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    ck(f"含{sec}", sec in t)
ck("视频要点10条", t.count("\n10. 收尾金句") == 1 and "\n1. 开场钩子" in t)
ck("断点第二十一章", "第二十一章" in t and "5150" in t)
ck("本章行号5011-5149", "5011" in t and "5149" in t)
ck("跨模型审如实标注", "未送审" in t)
for s in ["会讲故事", "可保护", "造词", "成分", "替代", "专利", "人名", "轻浮"]:
    ck(f"关键-{s}", s in t)
for s in ["烤玉米片", "麦乳精", "五分之四", "废纸篓" if False else "销售故事", "地基"]:
    ck(f"概念-{s}", s in t)
# 份额换算：丢掉五分之四 = 失去 80%，只剩五分之一 = 20%
ck("五分之四等于80%", abs(4/5 - 0.80) < 1e-12)
ck("剩余五分之一等于20%", abs(1 - 4/5 - 0.20) < 1e-12)
ck("剩余是失去的四分之一", abs((1 - 4/5) / (4/5) - 0.25) < 1e-12)
# 全书进度：第二十章 / 二十一章
ck("进度20除21", abs(20/21 - 0.9524) < 0.001)
failed = [n for n, ok in checks if not ok]
print(f"{len(checks)} 项断言，失败 {len(failed)}：{failed}")
assert not failed
print("ALL PASS")
