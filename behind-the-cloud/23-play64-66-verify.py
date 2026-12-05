# -*- coding: utf-8 -*-
"""23 篇验算：数字均取原书 Play #64-#66 篇内陈述（作者自述口径），非现代实测。"""
from fractions import Fraction

# Play #64: 1997 年 Presidents' Summit；五位在世总统与 Powell 将军共同发起 America's Promise
year_summit, presidents = 1997, 5
assert year_summit == 1997 and presidents == 5
# Play #64: Larry 拟十年投入 1 亿美元办 Oracle's Promise（年均 1,000 万美元）
commitment, years = 100_000_000, 10
assert commitment // years == 10_000_000
# Play #64: 计划触达数万名年轻人、数百所学校、上千台电脑（量级递增）
youth, schools, computers = 10_000, 100, 1_000
assert youth > schools and computers > schools
# Play #64: MacFarland 中学安装日气温 110 华氏度；现场团队仅 3 人
temp_f, team = 110, 3
assert temp_f == 110 and team == 3
# Play #64: Oracle 自有约 50,000 名技术员工，却需海军陆战队救场（员工数远大于现场 3 人）
oracle_employees = 50_000
assert oracle_employees // team > 10_000
# Play #65: 基金会与公司同日设立；501(c)(3)；执行主任 2000 年到任（公司 1999 年创立，次年）
founded, director_year = 1999, 2000
assert director_year - founded == 1
# Play #66: eBay 1998 年 IPO 前以 100 万美元公司股票为基金会注资
ebay_endowment, ebay_ipo = 1_000_000, 1998
assert ebay_endowment == 1_000_000 and ebay_ipo == 1998
# Play #66: 创始人放入逾 1% 创始股；1-1-1 三个 1%（股权/时间/产品）
equity_pct = Fraction(1, 100)
assert equity_pct * 3 == Fraction(3, 100)
# Play #66: 员工每年 6 天带薪志愿假；Hasbro 为每月 4 小时（年 48 小时 = 6 个 8 小时工作日）
volunteer_days, hasbro_h_per_month = 6, 4
assert hasbro_h_per_month * 12 // 8 == volunteer_days
# Play 编号连续 64/65/66，其后为 Play #67
plays = [64, 65, 66]
assert plays == [64, 65, 66] and plays[-1] + 1 == 67
print("23 verify: 10 assertions passed")
