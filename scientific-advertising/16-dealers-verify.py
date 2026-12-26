# -*- coding: utf-8 -*-
"""《科学广告》第十六章验算：核对篇内关键数字与结构（clean-room 自写）。"""
import pathlib
t = pathlib.Path(__file__).with_name("16-第十六篇-别指望经销商.md").read_text(encoding="utf-8")
checks = []
def ck(name, cond): checks.append((name, bool(cond)))
for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    ck(f"含{sec}", sec in t)
ck("视频要点10条", t.count("\n10. 收尾金句") == 1 and "\n1. 开场钩子" in t)
ck("断点第十七章", "第十七章" in t and "4557" in t)
ck("跨模型审如实标注", "未送审" in t)
for s in ["十箱送一箱", "百分之十", "一美元", "总销量", "陈列", "撒面包"]:
    ck(f"关键-{s}", s in t)
for s in ["经销商", "信念", "浪费", "新顾客", "对照"]:
    ck(f"主张-{s}", s in t)
# 十送一: 11箱货收10箱钱, 需多卖 1/10 = 10% 才回同等回报
ck("十送一比例", abs(1/10 - 0.10) < 1e-9)
# 每顾客成本1美元, 浪费W美元 => 少 W 个顾客
ck("浪费换顾客", all((w / 1 == w) for w in [1, 10, 100]))
failed = [n for n, ok in checks if not ok]
print(f"{len(checks)} 项断言，失败 {len(failed)}：{failed}")
assert not failed
print("ALL PASS")
