# -*- coding: utf-8 -*-
"""《科学广告》第十七章验算：核对篇内结构与关键概念（clean-room 自写）。"""
import pathlib
t = pathlib.Path(__file__).with_name("17-第十七篇-个性.md").read_text(encoding="utf-8")
checks = []
def ck(name, cond): checks.append((name, bool(cond)))
for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    ck(f"含{sec}", sec in t)
ck("视频要点10条", t.count("\n10. 收尾金句") == 1 and "\n1. 开场钩子" in t)
ck("断点第十八章", "第十八章" in t and "4687" in t)
ck("跨模型审如实标注", "未送审" in t)
for s in ["讨喜", "署名", "没有灵魂的公司", "演员", "语气", "重新认识"]:
    ck(f"关键-{s}", s in t)
for s in ["粗粝诚实", "好伙伴", "权威", "少女", "信任"]:
    ck(f"分型-{s}", s in t)
# 人设分型恰为三类
ck("三类人设", all(x in t for x in ["诚实", "好伙伴", "权威"]))
failed = [n for n, ok in checks if not ok]
print(f"{len(checks)} 项断言，失败 {len(failed)}：{failed}")
assert not failed
print("ALL PASS")
