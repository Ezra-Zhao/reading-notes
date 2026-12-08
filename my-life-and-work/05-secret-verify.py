#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""05 第四章验证脚本：纯标准库，断言取自原书第四章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
vanadium = {"needed_f": 3000, "ordinary_f": 2700, "tensile_lb": 170000, "old_low_lb": 60000, "old_high_lb": 70000}
steels = {"types": 20, "vanadium_types": 10, "before_max": 4}  # 二十种钢、约十种含钒、此前不超过四种
model_t = {"units": 4, "lb_per_cu_in": 7.95, "bore_in": 3.75, "stroke_in": 4.0, "wheelbase_in": 100, "weight_lb": 1200}
models = {"count": 8, "A_hp": 8, "B_hp": 24, "K_hp": 40, "K_lb": 2000, "NR_lb": 1050, "A_lb": 1250}
company = {"y1_emp": 311, "y1_cars": 1708, "y1908_emp": 1908, "y1908_cars": 6181, "branches1908": 14,
           "t_season": 10607, "y1909_10": 18664, "y1910_11": 34528, "y1911_emp": 4110}
prices = {"touring_1908": 850, "raise_general": 100, "raise_roadster": 75, "touring_raised": 950, "touring_1910": 780}
axe = {"per_week": 8, "price_usd": 1.5}  # 斧柄老人：一周八根、每根1.5美元
england = {"cars_1911": 14060, "ben_nevis_ft": 4600}

assert vanadium["needed_f"] - vanadium["ordinary_f"] == 300  # 炉温差300华氏度
assert 2.4 < vanadium["tensile_lb"] / vanadium["old_high_lb"] < 2.5  # 170000/70000≈2.43
assert vanadium["tensile_lb"] > vanadium["old_low_lb"]
assert steels["types"] == 20 and steels["vanadium_types"] == 10 and steels["types"] // steels["before_max"] == 5
assert model_t["units"] == 4 and model_t["lb_per_cu_in"] == 7.95
assert model_t["bore_in"] == 3.75 and model_t["stroke_in"] == 4.0 and model_t["wheelbase_in"] == 100
assert model_t["weight_lb"] == 1200 and model_t["weight_lb"] < models["K_lb"]  # 现款轻于六缸车
assert models["count"] == 8 and models["K_hp"] > models["B_hp"] > models["A_hp"]  # 40>24>8，K最高
assert models["K_lb"] == 2000 and models["NR_lb"] == 1050 and models["A_lb"] == 1250
assert company["y1_emp"] == 311 and company["y1_cars"] == 1708
assert company["y1908_emp"] == 1908 and company["y1908_cars"] == 6181 and company["branches1908"] == 14
assert company["t_season"] > company["y1908_cars"]  # T型首季10607辆超1908全年
assert 5.5 < company["y1910_11"] / company["y1908_cars"] < 5.7  # 34528/6181≈5.58倍
assert 2.1 < company["y1911_emp"] / company["y1908_emp"] < 2.2  # 4110/1908≈2.15倍，人未成比例
assert company["y1909_10"] == 18664 and company["y1909_10"] > company["t_season"]
assert prices["touring_1908"] + prices["raise_general"] == prices["touring_raised"]  # 850+100=950
assert prices["raise_roadster"] == 75 and prices["touring_raised"] - prices["touring_1910"] == 170  # 950-780=170
assert axe["per_week"] * axe["price_usd"] == 12.0  # 周入12美元
assert england["cars_1911"] == 14060 and england["ben_nevis_ft"] == 4600
print("05 verify: 12 assertions passed")
