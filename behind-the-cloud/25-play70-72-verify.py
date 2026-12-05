# -*- coding: utf-8 -*-
"""25 篇验算：数字均取原书 Play #70-#72 篇内陈述（作者自述口径），非现代实测。"""
from fractions import Fraction

# Play #70: 2004 年夏 IPO 在纽交所上市，一天为基金会筹得逾 1,200 万美元
ipo_year, ipo_raised = 2004, 12_000_000
assert ipo_year == 2004 and ipo_raised >= 12_000_000
# Play #70: BizAcademy 是 4 天创业工作坊；BizWorld 由 Tim Draper 于 1993 年创办，灵感来自其 8 岁女儿
academy_days, bizworld_year, daughter_age = 4, 1993, 8
assert academy_days == 4 and bizworld_year == 1993 and daughter_age == 8
# Play #70: Samuel 团队盆栽定价 25 美元，比其他团队贵约 10 美元（即他人约 15 美元）
price, premium = 25, 10
assert price - premium == 15 and premium > 0
# Play #70: 逾 50% 参与学生匹配到实习；全球办公室每年夏季约 30 名实习生；已办 15 期学院
match_rate, interns, academies = Fraction(1, 2), 30, 15
assert match_rate >= Fraction(1, 2) and interns == 30 and academies == 15
# Play #71: 公司正式推出后不到 6 个月接到 Business Today 求助；该刊 1968 年由 3 名普林斯顿本科生创办
months_to_first_call, bt_year, bt_founders = 6, 1968, 3
assert months_to_first_call == 6 and bt_year == 1968 and bt_founders == 3
# Play #71: Rainforest2Reef 守护墨西哥 180 万英亩保护区；用上服务后收入增至 5 倍
acres, revenue_x = 1_800_000, 5
assert acres == 1_800_000 and revenue_x == 5
# Play #71: 到 2008 年逾 5,000 家非营利组织、遍布 52 个国家在用捐赠版应用
nonprofits, countries, by_year = 5000, 52, 2008
assert nonprofits >= 5000 and countries == 52 and by_year - ipo_year == 4
# Play #72: Bluewolf 2002 年来电求教；其 200 名员工、每年 2 个大学奖学金名额、公益实施覆盖纽约 30 所学校
call_year, employees, scholarships, schools = 2002, 200, 2, 30
assert call_year == 2002 and employees == 200 and scholarships == 2 and schools == 30
# Play #72: Theikos 为联合国世界粮食计划署亚洲业务上线定制系统用时不到 5 周
wfp_weeks = 5
assert wfp_weeks == 5
# Play 编号连续 70/71/72，其后为 Play #73；Google.org 价值逾 20 亿美元
plays = [70, 71, 72]
google_org = 2_000_000_000
assert plays == [70, 71, 72] and plays[-1] + 1 == 73 and google_org >= 2_000_000_000
print("25 verify: 10 assertions passed")
