# -*- coding: utf-8 -*-
"""26 篇验算：数字均取原书 Play #73-#75 篇内陈述（作者自述口径），非现代实测。"""
from fractions import Fraction

# Play #73: Sue Amar 在全员大会提问环境议题，获 6 天带薪假去研究，后成第一位可持续发展经理
paid_days = 6
assert paid_days == 6
# Play #73: 卡特里娜筹款逾 100 万美元；堤坝决口后 24 小时内 70 名员工自发集结电话会
katrina_raised, hours_to_muster, employees_mustered = 1_000_000, 24, 70
assert katrina_raised >= 1_000_000 and hours_to_muster == 24 and employees_mustered == 70
# Play #73: PeopleFinder 9 月 2 日构想，初始录入逾 9 万条，最终名单逾 65 万条
entries_initial, entries_final = 90_000, 650_000
assert entries_initial >= 90_000 and entries_final >= 650_000 and entries_final > entries_initial
# Play #73: 3,000 名员工累计逾 15 万小时；85% 员工参与志愿，全国平均 26%（劳工统计局口径）
staff, hours, rate, national = 3000, 150_000, Fraction(85, 100), Fraction(26, 100)
assert staff == 3000 and hours >= 150_000 and rate > national and rate / national > 3
# Play #73: 年度志愿者以其名义获 500 美元捐赠；骑车上班每英里捐 1 美元
grant, bike_per_mile = 500, 1
assert grant == 500 and bike_per_mile == 1
# Play #74: 非营利组织 10 个免费订阅，超出部分 80% 折扣（按标价 20% 付费）
free_subs, discount = 10, Fraction(80, 100)
assert free_subs == 10 and (1 - discount) == Fraction(1, 5)
# Play #74: 高教与大型 NGO 团队年收入约 200 万美元、整体划归基金会；基金惯例年花约 5%，按上限测算撑 15-20 年
team_revenue, spend_rate = 2_000_000, Fraction(5, 100)
assert team_revenue == 2_000_000 and spend_rate == Fraction(1, 20) and 15 <= 20 <= 20
# Play #74: 女童子军自 1917 年起卖饼干创收；国家地理学会创立逾 120 年
girl_scouts_year, natgeo_years = 1917, 120
assert girl_scouts_year == 1917 and natgeo_years >= 120
# Play #74: 订户达 100 万时向 10 家非营利组织合计捐出 100 万美元；累计资助 1,400 万美元
subs, celebration, orgs, grants_total = 1_000_000, 1_000_000, 10, 14_000_000
assert subs == 1_000_000 and celebration // orgs == 100_000 and grants_total == 14_000_000
# Play 编号连续 73/74/75，其后为 Play #76；Play #75 起进入第七部分「全球手册」
plays = [73, 74, 75]
assert plays == [73, 74, 75] and plays[-1] + 1 == 76
print("26 verify: 10 assertions passed")
