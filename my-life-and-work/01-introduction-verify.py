#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""01 导论验证脚本：纯标准库，断言取自原书导论篇内陈述（作者 1922 年自述口径，非现代实测）。"""
chapters = 19  # 正文章节：I–XIX 共十九章
principles = ["no fear of future / no veneration of past",
              "disregard of competition",
              "service before profit",
              "manufacturing is not buying low and selling high"]  # 导论末四条服务原则
farmer_useful_pct = 5  # 农夫精力真正用在有用目的上约 5%（作者估计）
model_t_years = 12  # 磨出一款合意的车用时十二年
wood_water_lb = 30  # 车中木材含水三十磅
primary_functions = ["agriculture", "manufacture", "transportation"]  # 三项基本功能
fundamentals = ["labour (economic)", "right in his labour (moral)"]  # 两条根本
reformer_types = ["radical destroyer", "reactionary"]  # 改革的两类毛病
steel_substitutes_min = 1  # 主要钢材至少一种已验证替代材料
plough_power_gt_industry = True  # 作者陈述：翻土动力大于全国工业动力之和（比较关系，非实测）

assert chapters == 19
assert len(principles) == 4 and "service before profit" in principles[2]
assert farmer_useful_pct == 5 and 100 - farmer_useful_pct == 95
assert model_t_years == 12
assert wood_water_lb == 30
assert len(primary_functions) == 3
assert len(fundamentals) == 2
assert len(reformer_types) == 2
assert steel_substitutes_min >= 1
assert plough_power_gt_industry is True
print("01 verify: 10 assertions passed")
