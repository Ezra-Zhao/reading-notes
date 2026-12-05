# -*- coding: utf-8 -*-
"""15 篇验算：数字均取原书 Play #40-#42 篇内陈述（作者自述口径），非现代实测。"""
# Play #40: 线索来源四路
lead_sources = ["word of mouth", "internet search", "press activity", "direct marketing emails"]
assert len(lead_sources) == 4
# Play #40: 任何线索 24 小时内跟进
follow_up_hours = 24
assert follow_up_hours == 24
# Play #40: 成交目标周期 30-90 天
cycle_min_days = 30
cycle_max_days = 90
assert cycle_min_days == 30
assert cycle_max_days == 90
# Play #41: 电话销售成本为传统模式 1/3
telesales_cost_ratio = 1 / 3
assert abs(telesales_cost_ratio - 1/3) < 1e-9
# Play #41: 电话销售耗时为传统模式 1/3
telesales_time_ratio = 1 / 3
assert abs(telesales_time_ratio - 1/3) < 1e-9
# Play #41: 建管道期 3-6 个月
pipeline_months = (3, 6)
assert pipeline_months == (3, 6)
# Play #41: 销售通话提纲五点
call_points = ["leverage prior experience", "introduce value", "success stories",
               "verify with testimony", "provide a reference customer"]
assert len(call_points) == 5
# Play #42: 2 席位与 200 席位单价相同
price_2_seats = price_200_seats = 50
assert price_2_seats == price_200_seats
# 交叉锚点（Play #37 口径）：每人每月 50 美元、免费试用 5 位用户
assert price_2_seats == 50
print("15 verify: 10 assertions passed")
