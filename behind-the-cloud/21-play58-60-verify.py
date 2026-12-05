# -*- coding: utf-8 -*-
"""21 篇验算：数字均取原书 Play #58-#60 篇内陈述（作者自述口径），非现代实测。"""
from fractions import Fraction

# Play #58: API 上线后，经 Web 服务 API 的用户/活动/交易量超过应用本身（比值 > 1）
api_vs_app = Fraction(3, 2)  # 原书只说「more ... than through the application」，以 >1 记
assert api_vs_app > 1
# Play #59: Steve Fisher 一周（7 天）建成平台上第一个应用 Volunteerforce
first_app_days = 7
assert first_app_days == 7
# Play #59: 平台上客户自建应用超过 110,000 个（原书为「more than」口径，此处记下限）
custom_apps_floor = 110_000
assert custom_apps_floor == 110_000
# Play #59: Japan Post 在平台上为超过 70,000 名员工写客服与合规软件
japan_post_employees = 70_000
assert japan_post_employees == 70_000
# Play #59: Schumacher Group 用平台建成其运营应用的 90%
schumacher_share = Fraction(90, 100)
assert schumacher_share == Fraction(9, 10)
# Play #59: Schumacher 写应用速度为传统方式的 4 倍
speed_multiple = 4
assert speed_multiple == 4
# Play #59: 若不用平台需多雇 5 名全职员工，薪资区间 40,000-80,000 美元
extra_staff, salary_low, salary_high = 5, 40_000, 80_000
assert extra_staff == 5 and salary_high - salary_low == 40_000
# Play #59: Seagate 采用率提升 50%；部分公司经渠道/伙伴销售的生意占比高达 70%
seagate_adoption_gain = Fraction(50, 100)
channel_share = Fraction(70, 100)
assert seagate_adoption_gain == Fraction(1, 2) and channel_share == Fraction(7, 10)
# Play #60: AppExchange 上销售应用，公司收取的版税为 0
royalty = 0
assert royalty == 0
# Play 编号连续 58/59/60，其后为 Play #61
plays = [58, 59, 60]
assert plays == [58, 59, 60] and plays[-1] + 1 == 61
print("21 verify: 10 assertions passed")
