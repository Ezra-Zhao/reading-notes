# -*- coding: utf-8 -*-
"""《科学广告》第十五章验算：核对篇内关键数字与结构（clean-room 自写）。"""
import pathlib
t = pathlib.Path(__file__).with_name("15-第十五篇-测试战役.md").read_text(encoding="utf-8")
checks = []
def ck(name, cond): checks.append((name, bool(cond)))
for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    ck(f"含{sec}", sec in t)
ck("视频要点10条", t.count("\n10. 收尾金句") == 1 and "\n1. 开场钩子" in t)
ck("断点第十六章", "第十六章" in t and "4410" in t)
ck("跨模型审如实标注", "未送审" in t)
for s in ["四五个城镇", "三千到五千美元", "百分之九十一", "一千美元", "五十多个", "百分之七十五", "二十六个", "一赔一百", "最后上诉法院"]:
    ck(f"关键-{s}", s in t)
for s in ["复购", "回款", "化学家", "代理人", "平均数", "样品"]:
    ck(f"主张-{s}", s in t)
# 成本降75% => 剩余25% => 有效倍数 1/0.25=4
ck("四倍有效", abs(1/(1-0.75) - 4) < 1e-9)
# 1000顾客成本推100万: 倍数1000
ck("样本倍数", 1000000/1000 == 1000)
# 91%赞成 => 反对9%
ck("反对比例", abs((1-0.91)-0.09) < 1e-9)
# 测试成本区间中点4000
ck("测试成本中点", (3000+5000)/2 == 4000)
failed = [n for n, ok in checks if not ok]
print(f"{len(checks)} 项断言，失败 {len(failed)}：{failed}")
assert not failed
print("ALL PASS")
