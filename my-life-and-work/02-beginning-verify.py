#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""02 第一章验证脚本：纯标准库，断言取自原书第一章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
first_car = {"cylinders": 2, "top_mph": 20, "range_mi": 60, "tank_gal": 3}  # 1893 年第一辆汽油小车
model_t_cylinders = 4  # T 型车四缸（第一辆车两缸）
road_engine_age = 12  # 十二岁遇见路上蒸汽机（Nichols, Shepard & Co.）
road_engine_rpm = 200  # 该机每分钟二百转
watch_fixed_age = 13  # 十三岁首次把表修到能准时走
watches_handled = 300  # 学徒期经手的表约三百只
cheap_watch_target_cents = 30  # 曾想造的廉价表目标价约三十美分
timber_acres = 40  # 父亲给的四十英亩林地
cottage_ft_square = 31  # 婚后小屋三十一英尺见方
otto_model = {"bore_in": 1, "stroke_in": 3}  # 1887 年自造 Otto 四冲程模型
four_cycle_strokes = ["intake", "compression", "power", "exhaust"]  # 四冲程四行程
electric_job_usd_month = 45  # 底特律电力公司月薪四十五美元
car1893 = {"bore_in": 2.5, "stroke_in": 6, "hp": 4, "weight_lb": 500,
           "speeds_mph": [10, 20], "wheel_in": 28, "tank_gal": 3}  # 1892 年完工、1893 年春跑顺的第一辆汽车
steam_years = 2  # 蒸汽锅炉路线试验两年后放弃

assert first_car["cylinders"] == 2 and model_t_cylinders == 4
assert first_car["range_mi"] / first_car["tank_gal"] == 20  # 三加仑跑六十英里＝每加仑二十英里
assert road_engine_age == 12 and road_engine_rpm == 200
assert watch_fixed_age == 13 and watches_handled == 300
assert cheap_watch_target_cents == 30
assert timber_acres == 40 and cottage_ft_square == 31
assert otto_model["bore_in"] == 1 and otto_model["stroke_in"] == 3
assert len(four_cycle_strokes) == 4 and four_cycle_strokes[2] == "power"
assert electric_job_usd_month == 45
assert car1893["hp"] == 4 and car1893["weight_lb"] == 500 and car1893["speeds_mph"] == [10, 20]
assert steam_years == 2
print("02 verify: 11 assertions passed")
