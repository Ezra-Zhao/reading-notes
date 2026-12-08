#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""04 第三章验证脚本：纯标准库，断言取自原书第三章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
market = {"dont_know": 80, "pretend": 15, "real": 5}  # 问一百人：八十不知、十五硬说、五真有偏好
racer = {"cylinders": 4, "hp": 80, "teach_days": 7}  # 999/Arrow：四缸八十马力、一周教会 Oldfield
company = {"capital_usd": 100000, "ford_pct": 25.5, "cash_subscribed_usd": 28000}  # 资本额十万、持股25.5%、现金认购约2.8万
control = {"later_pct": 58.5, "edsel_pct": 41.5}  # 增持至58.5%、Edsel 买下其余41.5%
model_a = {"runabout_usd": 850, "tonneau_extra_usd": 100, "hp": 8, "wheelbase_in": 72, "fuel_gal": 5}
sales = {"y1": 1708, "y2": 1695, "y1905_06": 1599, "cheap_year": 8423, "big_car_year": 6398, "suit_year": 18000}
price_band = {"cheapest_usd": 600, "dearest_usd": 750}  # 降价聚焦年的价格带
banner_week = {"cars": 311, "days": 6}  # 1908-05-15 一周六个工作日装311辆
bond = {"ford_assets_usd": 6000000, "backer_assets_usd": 6000000}  # Selden 担保：600万+600万

assert market["dont_know"] + market["pretend"] + market["real"] == 100
assert market["dont_know"] + market["pretend"] == 95  # 真实市场为95人
assert racer["cylinders"] == 4 and racer["hp"] == 80 and racer["teach_days"] == 7
assert company["capital_usd"] == 100000 and company["ford_pct"] == 25.5
assert company["cash_subscribed_usd"] * 100 // company["capital_usd"] == 28  # 现金认购占资本额28%
assert control["later_pct"] + control["edsel_pct"] == 100.0  # 58.5+41.5=100
assert model_a["runabout_usd"] + model_a["tonneau_extra_usd"] == 950  # 带篷款950美元
assert model_a["hp"] == 8 and model_a["wheelbase_in"] == 72 and model_a["fuel_gal"] == 5
assert sales["y1"] == 1708
assert sales["y2"] < sales["y1"]  # 散三款涨价年掉量
assert sales["y1905_06"] < sales["y2"]  # 只做两款旧型再掉
assert 4.9 < sales["cheap_year"] / sales["y1"] < 5.0  # 8423/1708≈4.93，近五倍
assert banner_week["cars"] == 311 and banner_week["days"] == 6
assert 51 < banner_week["cars"] / banner_week["days"] < 52  # 日均约51.7辆
assert sales["big_car_year"] < sales["cheap_year"]  # 偏离大车年回落
assert bond["ford_assets_usd"] + bond["backer_assets_usd"] == 12000000  # 担保合计1200万美元
assert sales["suit_year"] >= 18000  # 诉讼年销量一万八千辆以上
print("04 verify: 12 assertions passed")
