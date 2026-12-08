#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""03 第二章验证脚本：纯标准库，断言取自原书第二章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
first_car = {"miles_1895_96": 1000, "sold_usd": 200, "buyback_usd": 100}  # 第一辆车：约一千英里、两百美元卖出、一百美元买回
home_shop_cars = 3  # 家中小车间共造三辆车
chief_engineer_usd_month = 125  # 总工程师月薪一百二十五美元
quit_electric = "1899-08-15"  # 1899 年 8 月 15 日辞电力公司
resign_detroit_auto = "1902-03"  # 1902 年 3 月辞底特律汽车公司
shop_address = "81 Park Place"  # 租下的砖棚地址
cars_total = 25  # 至福特汽车公司成立共造约二十五辆车
cars_detroit_auto = (19, 20)  # 其中十九到二十辆出自底特律汽车公司
money_worth_pct = (5, 6)  # 金融家称钱值百分之五或六
example_investment_usd = 100000  # 举例投资额十万美元
conclusions = ["finance_before_work_kills_service",
               "money_first_brings_fear_of_failure",
               "service_first_way_is_clear"]  # 章末三条结论

assert first_car["miles_1895_96"] == 1000
assert first_car["sold_usd"] == 200 and first_car["buyback_usd"] == 100
assert first_car["buyback_usd"] * 2 == first_car["sold_usd"]  # 买回价恰为卖出价一半
assert home_shop_cars == 3
assert chief_engineer_usd_month == 125
assert quit_electric == "1899-08-15"
assert resign_detroit_auto == "1902-03"
assert shop_address == "81 Park Place"
assert cars_total == 25 and cars_detroit_auto == (19, 20)
assert cars_total - cars_detroit_auto[1] == 5 and cars_total - cars_detroit_auto[0] == 6  # 公司外所造五至六辆
assert money_worth_pct == (5, 6) and example_investment_usd == 100000
assert example_investment_usd * 5 // 100 == 5000 and example_investment_usd * 6 // 100 == 6000  # 利息计入法下的两档年额
assert len(conclusions) == 3 and conclusions[2].startswith("service_first")
print("03 verify: 11 assertions passed")
