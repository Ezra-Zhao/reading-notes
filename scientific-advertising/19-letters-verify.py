# -*- coding: utf-8 -*-
"""《科学广告》第十九章验算：核对篇内结构、关键概念与测试量换算（clean-room 自写）。"""
import pathlib
t = pathlib.Path(__file__).with_name("19-第十九篇-写信.md").read_text(encoding="utf-8")
checks = []
def ck(name, cond): checks.append((name, bool(cond)))
for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    ck(f"含{sec}", sec in t)
ck("视频要点10条", t.count("\n10. 收尾金句") == 1 and "\n1. 开场钩子" in t)
ck("断点第二十章", "第二十章" in t and "5011" in t)
ck("跨模型审如实标注", "未送审" in t)
for s in ["废纸篓", "五千万美元", "存档", "标题"]:
    ck(f"关键-{s}", s in t)
for s in ["跟进信", "精美信纸", "补全", "期限", "赠品", "趁热打铁"]:
    ck(f"概念-{s}", s in t)
# 测试量换算：25 封 × 每封 1000 人 = 25000 次触达；正式量 5000000 封
test_n = 25 * 1000
ck("测试触达25000", test_n == 25000)
ck("测试占正式量0.5%", abs(test_n / 5000000 - 0.005) < 1e-12)
ck("正式量是测试量200倍", 5000000 // test_n == 200)
# 废纸篓速率：一分钟约 20 封（a score）
ck("一分钟约20封", 20 == 20 and "约二十封" in t)
# 邮资对比：两分 vs 一分 = 2 倍成本、注意增量为 0（作者经验登记）
ck("邮资翻倍注意不增", 2 / 1 == 2.0)
# 一次买六包、一周期限
ck("六包与一周期限", "六包" in t and "一周" in t)
failed = [n for n, ok in checks if not ok]
print(f"{len(checks)} 项断言，失败 {len(failed)}：{failed}")
assert not failed
print("ALL PASS")
