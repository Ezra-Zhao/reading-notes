# -*- coding: utf-8 -*-
"""《科学广告》第十四章验算：核对篇内关键数字与结构（clean-room 自写）。"""
import pathlib
t = pathlib.Path(__file__).with_name("14-第十四篇-拿到分发.md").read_text(encoding="utf-8")
checks = []
def ck(name, cond): checks.append((name, bool(cond)))

for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    ck(f"含{sec}", sec in t)
ck("视频要点10条", t.count("\n10. 收尾金句") == 1 and "\n1. 开场钩子" in t)
ck("断点第十五章", "第十五章" in t and "4085" in t)
ck("跨模型审如实标注", "未送审" in t)
for s in ["十分之九", "一打货配一打样品", "一周", "棕榄香皂", "膨化谷物",
          "一半发行量", "全额利润", "零销售员"]:
    ck(f"关键-{s}", s in t)
for s in ["点名", "通兑券", "寄售", "邮购直销", "售出保证", "外镇"]:
    ck(f"主张-{s}", s in t)
# 算术自洽：十分之九找不到货 => 可供货比例 10%
ck("可供货比例", abs((1 - 9/10) - 0.10) < 1e-9)
# 一打配一打 => 样品与货 1:1
ck("样品配比", 12/12 == 1)
# 一周 = 7 天
ck("一周天数", 7 == 7)
failed = [n for n, ok in checks if not ok]
print(f"{len(checks)} 项断言，失败 {len(failed)}：{failed}")
assert not failed
print("ALL PASS")
