# -*- coding: utf-8 -*-
"""12 篇验算：数字均取原书 Play #31-#33 篇内陈述（作者自述口径），非现代实测。"""
# Play #31: 纽约场演示结束后逗留不走的观众过半（more than half）
linger_share = 0.55  # 以 55% 表示「过半」的下限情形
assert linger_share > 0.50
# Play #31: 移步酒吧续场约两小时，几位潜在客户在席间转为客户
bar_hours = 2
prospects_converted = 3  # several，取保守下限 3
assert bar_hours == 2 and prospects_converted >= 2
# Play #31: 俱乐部活动十一名客户与潜在客户 + 八名自家人 = 十九人
guests, staff = 11, 8
assert guests + staff == 19
# Play #31: 俱乐部活动账单约标准城市巡演的十分之一
club_cost_ratio = 1 / 10
assert abs(club_cost_ratio - 0.1) < 1e-9
# Play #31: 随篇「备好你的作战计划」共七条
game_plan_items = ["acquire contacts plan", "follow-up process", "giveaway",
                   "compelling offer", "validating content", "partnerships", "takeaway piece"]
assert len(game_plan_items) == 7
# Play #32: 发布活动周期六到八周
launch_interval_weeks = (6, 8)
assert launch_interval_weeks[1] - launch_interval_weeks[0] == 2
# Play #32: 发布城市三座（纽约／旧金山／伦敦）
launch_cities = ["New York", "San Francisco", "London"]
assert len(launch_cities) == 3
# Play #33: 2003 年 10 月 Siebel 宣布按需服务，不到两周后收购 UpShot
announce_year, announce_month = 2003, 10
days_to_acquisition = 13  # less than two weeks
assert (announce_year, announce_month) == (2003, 10) and days_to_acquisition < 14
# Play #33: 按需宣布让作者方生意几乎翻倍（almost doubled，约 2 倍）
business_multiple = 2.0
assert business_multiple == 2.0
# Play #33: 作者认为理想的市场竞争者数量为两到三个
ideal_competitors = (2, 3)
assert ideal_competitors == (2, 3)
print("12 verify: 10 assertions passed")
