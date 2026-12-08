#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""08 第七章验证脚本：纯标准库，断言取自原书第七章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
from decimal import Decimal

jobs = {"total": 7882, "heavy": 949, "ordinary": 3338, "light": 3595}
light_fit = {"legless": 670, "one_leg": 2637, "armless": 2, "one_arm": 715, "blind": 10, "no_full_capacity": 4034}
classes = {"ops_min": 10, "ops_max": 30}
gear_man = {"years": 8, "saved_dollars": 40000}
bed = {"production_factor": Decimal("1.2"), "magneto_men_min": 15, "magneto_men_max": 20}
training = {"d1": 43, "w1": 36, "w2": 6, "y1": 14, "y6": 1}
y1919 = {"changes": 30155, "absent_dropped": 10334, "discharged": 80, "misrep": 56, "edu": 20, "undesirable": 4}
substandard = {"total": 9563, "parts": [123, 4, 207, 253, 37, 60, 4, 234]}
accident_causes = ["结构缺陷", "机器缺陷", "空间不足", "无防护", "不清洁", "光线差", "空气差", "衣着不合", "粗心", "无知", "心理状态", "缺乏协作"]
cleaners = {"men": 700}

# 一、工种普查加总 949+3338+3595=7882
assert jobs["heavy"] + jobs["ordinary"] + jobs["light"] == jobs["total"]
# 二、不需完整体能加总 670+2637+2+715+10=4034
assert sum(v for k, v in light_fit.items() if k != "no_full_capacity") == light_fit["no_full_capacity"]
# 三、4034/7882 约 51.2%，过半
assert light_fit["no_full_capacity"] / jobs["total"] > 0.5
assert abs(light_fit["no_full_capacity"] / jobs["total"] - 0.512) < 0.001
# 四、A/B/C 每级操作数区间 10–30
assert classes["ops_min"] == 10 and classes["ops_max"] == 30 and classes["ops_min"] < classes["ops_max"]
# 五、齿轮工八年约四万美元，年均约五千
assert gear_man["saved_dollars"] // gear_man["years"] == 5000
# 六、卧床产量约高 20% 即系数 1.2；磁电机拧螺母常备 15–20 人
assert bed["production_factor"] == Decimal("1.2") and bed["magneto_men_min"] < bed["magneto_men_max"]
# 七、训练时长分布合计 100%
assert sum(training.values()) == 100
# 八、正式开除构成 56+20+4=80
assert y1919["misrep"] + y1919["edu"] + y1919["undesirable"] == y1919["discharged"]
# 九、80 人约占 30155 次变动的 0.27%
assert abs(y1919["discharged"] / y1919["changes"] - 0.0027) < 0.0001
# 十、缺勤除名 10334 约占变动 34.3%
assert abs(y1919["absent_dropped"] / y1919["changes"] - 0.343) < 0.001
# 十一、次标准点名分项合计 922，小于总数 9563（其余为较轻障碍）
assert sum(substandard["parts"]) == 922 and sum(substandard["parts"]) < substandard["total"]
# 十二、事故主因恰十二项；专职清洁约 700 人
assert len(accident_causes) == 12 and cleaners["men"] == 700
print("08 verify: 12 assertions passed")
