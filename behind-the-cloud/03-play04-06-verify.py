# -*- coding: utf-8 -*-
"""03 篇验算：数字均取原书 Play #4-#6 篇内陈述（作者自述口径），非现代实测。"""
# Play #4: 引荐的合同工程师人数
engineers = 3
assert engineers == 3
# Play #5: 尼泊尔徒步六周 = 42 天
assert 6 * 7 == 42
# Play #6: 订阅价每月每用户 50 美元，年化 600
monthly = 50
assert monthly * 12 == 600
# Play #6: 该价为 Siebel 价格的 10%，反推 Siebel 约 500 美元/用户/月
siebel_monthly = monthly / 0.10
assert siebel_monthly == 500
# 年化对比：600 vs 6000，年省 5400
assert siebel_monthly * 12 - monthly * 12 == 5400
# 与 02 篇口径一致：月费区间下限 50 美元年化同为 600
assert 50 * 12 == monthly * 12
# 篇末冷静自查清单条数
checkpoints = ["present moment", "observe feelings", "do not take on others' feelings", "ask how to handle"]
assert len(checkpoints) == 4
# 1998 年 11 月拷问会到 1999 年创立：年份差 1
assert 1999 - 1998 == 1
# 「一成」即 10%
assert monthly / siebel_monthly == 0.10
# 本段关键组织：Left Coast Software 与 Saba，共 2 家
orgs = {"Left Coast Software", "Saba Software"}
assert len(orgs) == 2
print("03 verify: 10 assertions passed")
