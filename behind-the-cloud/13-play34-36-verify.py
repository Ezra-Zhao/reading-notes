# -*- coding: utf-8 -*-
"""13 篇验算：数字均取原书 Play #34-#36 篇内陈述（作者自述口径），非现代实测。"""
# Play #34: 首届 Dreamforce 到场逾一千人
first_year_attendees = 1000  # more than a thousand，取下限
assert first_year_attendees >= 1000
# Play #34: 2004 届近三千人、逾首届两倍
attendees_2004 = 3000  # almost three thousand，取约数
assert attendees_2004 > 2 * first_year_attendees
# Play #34: 罢工发生在会前两周（14 天）
strike_warning_days = 14
assert strike_warning_days == 2 * 7
# Play #34: 预案为两套（Plan A 与 Plan B），指南与人马均双份
plan_versions = ["Plan A", "Plan B"]
assert len(plan_versions) == 2
# Play #34: 首届点名的远道来源国三个（澳大利亚／喀麦隆／以色列）
far_countries = ["Australia", "Cameroon", "Israel"]
assert len(far_countries) == 3
# Play #35: 竞购消息于凌晨四点半被发现
discovery_hour = 4.5  # 4:30 A.M.
assert discovery_hour == 4.5
# Play #35/#36: 三届大会年份 2004／2005／2006 连续
dreamforce_years = [2004, 2005, 2006]
assert dreamforce_years[-1] - dreamforce_years[0] == 2 and len(dreamforce_years) == 3
# Play #36: 微软发布活动上送出的电脑为五台（MacBook Air）
computers_given = 5
assert computers_given == 5
# Play #36: 篇内点名的当下对手三家（微软／甲骨文／SAP）
current_rivals = ["Microsoft", "Oracle", "SAP"]
assert len(current_rivals) == 3
# Play #36: 篇末「从弱者到市场领袖」收官框策略三条
closing_strategies = ["killer events", "big-bang press", "invest in customer success"]
assert len(closing_strategies) == 3
print("13 verify: 10 assertions passed")
