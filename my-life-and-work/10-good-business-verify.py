#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""10 第九章验证脚本：纯标准库，断言取自原书第九章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
from decimal import Decimal

valve = {"miles_from_city": 18}
sales = {"y1912_13_factor": Decimal("2"), "y1913_14_growth_min": Decimal(1) / Decimal(3),
         "y1920_21_cars": 1250000, "y1920_21_vs_1913_14": Decimal("5")}
war = {"from": 1917, "to": 1919}
wage = {"min_now": 6, "min_1914": 5, "above_min_pct": 60}
merchant = {"expected_loss": 10000}
ford = {"inventory_cut": 17000000}

# 一、气门厂设在乡间十八英里外
assert valve["miles_from_city"] == 18
# 二、1912–1913 淡季销量几近翻倍（以 2 倍为约数登记）
assert sales["y1912_13_factor"] == 2
# 三、1913–1914 增幅逾三分之一（下限 1/3）
assert sales["y1913_14_growth_min"] == Decimal(1) / Decimal(3)
# 四、1920–1921 卖 1,250,000 辆约为 1913–1914 的 5 倍，反推 1913–1914 约 250,000 辆
assert sales["y1920_21_cars"] // int(sales["y1920_21_vs_1913_14"]) == 250000
# 五、5 倍 / 近翻倍 2 倍 = 2.5，量级自洽
assert sales["y1920_21_vs_1913_14"] / sales["y1912_13_factor"] == Decimal("2.5")
# 六、生产不随景气起伏的唯一例外为 1917–1919 三年军工期
assert war["to"] - war["from"] + 1 == 3
# 七、现最低工资 6 美元为 1914 年 5 美元的 1.2 倍
assert Decimal(wage["min_now"]) / Decimal(wage["min_1914"]) == Decimal("1.2")
# 八、约 60% 高于最低线，即约 40% 恰在最低线
assert 100 - wage["above_min_pct"] == 40
# 九、五金商预计库存认亏 10,000 美元
assert merchant["expected_loss"] == 10000
# 十、福特库存减记 17,000,000 美元，为五金商认亏的 1,700 倍
assert ford["inventory_cut"] // merchant["expected_loss"] == 1700
# 十一、17,000,000 美元按 1920–1921 的 1,250,000 辆均摊为每辆 13.6 美元（量级参照）
assert Decimal(ford["inventory_cut"]) / Decimal(sales["y1920_21_cars"]) == Decimal("13.6")
# 十二、本章为第九章，全书十九章，其后尚有十章
assert 19 - 9 == 10
print("10 verify: 12 assertions passed")
