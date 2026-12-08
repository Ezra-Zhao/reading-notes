#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""11 第十章验证脚本：纯标准库，断言取自原书第十章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
from decimal import Decimal, ROUND_HALF_UP

price = {1909: 950, 1917: 360, "y1921_low": 355, "writing": 497}
prod = {1909: 18664, 1917: 785432, 1921: 1250000}
tractor = {"p625": 625, "p395": 395, "claimed_cut_pct": 37}
discs = {"per_day": 150000, "used_per_day": 20000}
bolt = {"material_frac": Decimal(1) / Decimal(3), "saving_year": 500000}
sweep = {"value_year": 600000}
sugar = {"usual_max_lb": 10, "panic_low_lb": 100, "panic_high_lb": 200}
rouge = {"acres": 665, "invested": 40000000}
wage = {"d6": 6, "d5": 5}

# 一、价格 950 -> 360 共降 590 美元
assert price[1909] - price[1917] == 590
# 二、产量 18,664 -> 785,432 约为 42.1 倍（42.0–42.2 区间）
r = Decimal(prod[1917]) / Decimal(prod[1909])
assert Decimal("42.0") < r < Decimal("42.2")
# 三、1920-21 产量 1,250,000 约为首年 18,664 的 67.0 倍（66.9–67.1 区间）
r2 = Decimal(prod[1921]) / Decimal(prod[1909])
assert Decimal("66.9") < r2 < Decimal("67.1")
# 四、拖拉机 625 -> 395 直算降幅 36.8%，与原书所记 37% 约数相符（差 <0.5 个百分点）
cut = (Decimal(tractor["p625"] - tractor["p395"]) / Decimal(tractor["p625"]) * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
assert cut == Decimal("36.8") and abs(cut - tractor["claimed_cut_pct"]) < Decimal("0.5")
# 五、圆片利用率 20,000/150,000 = 2/15
assert Decimal(discs["used_per_day"]) / Decimal(discs["per_day"]) == Decimal(2) / Decimal(15)
# 六、螺栓用料为外购约 1/3，即省料约 2/3
assert 1 - bolt["material_frac"] == Decimal(2) / Decimal(3)
# 七、扫地回收 600,000 为螺栓年省额 500,000 的 1.2 倍
assert Decimal(sweep["value_year"]) / Decimal(bolt["saving_year"]) == Decimal("1.2")
# 八、糖荒抢购 100–200 磅为平日上限 10 磅的 10–20 倍
assert sugar["panic_low_lb"] // sugar["usual_max_lb"] == 10 and sugar["panic_high_lb"] // sugar["usual_max_lb"] == 20
# 九、River Rouge 每英亩投入逾 60,000 美元（量级参照）
assert rouge["invested"] // rouge["acres"] > 60000
# 十、六美元为五美元的 1.2 倍
assert Decimal(wage["d6"]) / Decimal(wage["d5"]) == Decimal("1.2")
# 十一、写作时价 497 较初价 950 低 453 美元
assert price[1909] - price["writing"] == 453
# 十二、本章为第十章，全书十九章，其后尚有九章
assert 19 - 10 == 9
print("11 verify: 12 assertions passed")
