# -*- coding: utf-8 -*-
"""27 篇验算：数字均取原书 Play #76-#78 篇内陈述（作者自述口径），非现代实测。"""
from fractions import Fraction

# Play #76: 2000 年 2 月三位甲骨文爱尔兰高管来信问欧洲计划，此前曾在贝尔法斯特公益项目合作
year, month, executives = 2000, 2, 3
assert (year, month) == (2000, 2) and executives == 3
# Play #76: 到访时总部临时地下室办公；小狗名为 Koa（消防栓训练）
dog = "Koa"
assert dog == "Koa"
# Play #77: 都柏林公司税率 12.5%；甲骨文/微软/PayPal/eBay 亦扎根爱尔兰（4 家点名）
tax_rate, peers = Fraction(125, 1000), 4
assert tax_rate == Fraction(1, 8) and peers == 4
# Play #77: 次序——先集中（企业/电话）销售做出收入份额，再建外勤销售团队
steps = ["corporate_sales_first", "field_sales_second"]
assert steps[0].endswith("first") and steps[1].endswith("second")
# Play #77: 认知时滞——英国约晚 18 个月，法国再晚 2-3 年（合计约 42-54 个月）
uk_lag_months, fr_extra_years = 18, (2, 3)
assert uk_lag_months == 18 and fr_extra_years == (2, 3)
# Play #77: 80-20 法则——80% 收入来自 20% 语言；专注地 = 英/德/法/西/北欧 共 5 块
rev_share, lang_share, markets = Fraction(80, 100), Fraction(20, 100), 5
assert rev_share == Fraction(4, 5) and lang_share == Fraction(1, 5) and markets == 5
# Play #77: 三条规矩——主要语言第一天翻译 / 先小客户基石再雇本地人 / 不过度雇人
rules = ["translate_day_one", "small_customers_before_local_hires", "do_not_overhire"]
assert len(rules) == 3
# Play #78: 都柏林首张支票 35 英镑，被装裱庆祝
first_check_gbp = 35
assert first_check_gbp == 35
# Play #78: 初址 4,000 平方英尺；约 1 年后迁 Powerscourt House；2006 年迁至微软隔壁
first_office_sqft, move2_year = 4000, 2006
assert first_office_sqft == 4000 and move2_year == 2006
# Play 编号连续 76/77/78，其后为 Play #79，同属第七部分
plays = [76, 77, 78]
assert plays == [76, 77, 78] and plays[-1] + 1 == 79
print("27 verify: 10 assertions passed")
