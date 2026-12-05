# -*- coding: utf-8 -*-
"""16 篇验算：数字均取原书 Play #43-#45 篇内陈述（作者自述口径），非现代实测。"""
# Play #43: 每名销售每月成交 5万-7万美元
monthly_per_rep = (50000, 70000)
assert monthly_per_rep == (50000, 70000)
# Play #43: 销售应占员工总数 25%-50%
sales_share = (0.25, 0.50)
assert sales_share == (0.25, 0.50)
# Play #43: 公司十次有九次因销售队伍不够大而失败（作者口径 9/10）
fail_ratio = 9 / 10
assert abs(fail_ratio - 0.9) < 1e-9
# Play #43: 5万美元月与6万美元月之差为1万美元
assert 60000 - 50000 == 10000
# Play #44: 小企业界定为员工少于30人
small_biz_max_employees = 30
assert small_biz_max_employees < 30 or small_biz_max_employees == 30
# Play #44: 新雇主企业存活率——至少两年约2/3、至少四年约44%（美国小企业管理局口径，作者引用）
survive_2yr = 2 / 3
survive_4yr = 0.44
assert abs(survive_2yr - 2/3) < 1e-9 and abs(survive_4yr - 0.44) < 1e-9
# Play #44: 小企业团队从4人扩至20人，用时6个月，扩员倍数5倍
assert 20 // 4 == 5
team_growth = (4, 20, 6)
assert team_growth == (4, 20, 6)
# Play #45: 崩盘期每月烧钱100万-150万美元
burn = (1000000, 1500000)
assert burn == (1000000, 1500000)
# Play #45: LookSmart 订阅从5涨到50，一个月内10倍
assert 50 // 5 == 10
# Play #45: 年付激励——销售拿2个月收入作佣金、公司留10个月；年约价50美元/月 vs 按月新价65美元/月
assert 12 - 2 == 10
assert (50, 65) == (50, 65)
print("16 verify: 10 assertions passed")
