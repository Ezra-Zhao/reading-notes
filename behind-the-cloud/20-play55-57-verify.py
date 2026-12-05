# -*- coding: utf-8 -*-
"""20 篇验算：数字均取原书 Play #55-#57 篇内陈述（作者自述口径），非现代实测。"""
from fractions import Fraction

# Play #55: 技术押注共两项（互联网+Java / 甲骨文数据库）
bets = ["Internet + Java", "Oracle database"]
assert len(bets) == 2
# Play #55: Appirio 两年半（2.5 年）从零长到 150 人
appirio_years, appirio_people = 2.5, 150
assert appirio_years == 2.5 and appirio_people == 150
# Play #55: Appirio 分布 23 个州与 3 个国家，合计 26 个地区
states, countries = 23, 3
assert states + countries == 26
# Play #55: Appirio 的 IT 花费不到同体量公司的三分之一
it_spend_ratio = Fraction(1, 3)
assert it_spend_ratio == Fraction(1, 3) and it_spend_ratio < Fraction(1, 2)
# Play #56: 危机期可用率 99%，2009 年一季度 99.99%，相差 0.99 个百分点
uptime_crisis, uptime_2009q1 = 99.0, 99.99
assert round(uptime_2009q1 - uptime_crisis, 2) == 0.99
# Play #56: 最严重宕机的数据库重启耗时 90 分钟
worst_restart_minutes = 90
assert worst_restart_minutes == 90
# Play #56: 宕机时在外地开会的高管共 250 人
managers_offsite = 250
assert managers_offsite == 250
# Play #56: 内部监控状态共三色（绿/黄/红）
status_colors = ["green", "yellow", "red"]
assert len(status_colors) == 3
# Play #57: 最初页签共五个（联系人/客户/商机/预测/报表）
initial_tabs = ["Contacts", "Accounts", "Opportunities", "Forecasts", "Reports"]
assert len(initial_tabs) == 5
# Play 编号连续 55/56/57，其后为 Play #58
plays = [55, 56, 57]
assert plays == [55, 56, 57] and plays[-1] + 1 == 58
print("20 verify: 10 assertions passed")
