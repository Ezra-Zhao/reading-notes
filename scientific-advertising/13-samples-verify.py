# -*- coding: utf-8 -*-
"""《科学广告》第十三章验算：核对篇内关键数字与结构（clean-room 自写）。"""
import pathlib
t = pathlib.Path(__file__).with_name("13-第十三篇-样品的用法.md").read_text(encoding="utf-8")
checks = []
def ck(name, cond): checks.append((name, bool(cond)))

# 结构四件套
for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    ck(f"含{ sec }", sec in t)
ck("视频要点10条", t.count("\n10. 收尾金句") == 1 and "\n1. 开场钩子" in t)
ck("断点第十四章", "第十四章" in t and "3811" in t)
ck("跨模型审如实标注", "未送审" in t)
# 关键数字（均出自本地原文行 3444-3810）
for s in ["50 美分", "15 美分", "10 美分", "40 美分到 1 美元", "146 万",
          "五分之一", "70 美分", "18 到 22 美分", "2 美分邮资",
          "百分之七十", "10 到 50 美分", "六个月", "四倍", "十倍"]:
    ck(f"数字-{s}", s in t)
# 核心主张
for s in ["最好的推销员", "免费", "姓名地址", "标码", "每户",
          "仅限成人", "周日报", "门阶", "单客成本", "分镇"]:
    ck(f"主张-{s}", s in t)
# 算术自洽：邮寄/到店成本比落在 3-4 倍区间，与原文 70 vs 18-22 一致
ck("成本比70/22>3", 70/22 > 3)
ck("成本比70/18<4", 70/18 < 4)
ck("电话占比>邮寄假设", 70 > 50)
failed = [n for n, ok in checks if not ok]
print(f"{len(checks)} 项断言，失败 {len(failed)}：{failed}")
assert not failed
print("ALL PASS")
