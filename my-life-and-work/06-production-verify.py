#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""06 第五章验证脚本：纯标准库，断言取自原书第五章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
from decimal import Decimal

tax = {"wage_cents_hr": 50, "pct": 10, "stories_new": 30, "stories_old": 5}
steps = {"employees": 12000, "steps_each": 10, "miles_stated": 50}
magneto = {"old_min": 20, "ops": 29, "mid_min": 13 + 10 / 60, "raised_min": 7, "final_min": 5, "raise_in": 8}
chassis = {"old_min": 12 * 60 + 28, "rope_min": 5 * 60 + 50, "final_min": 93, "line_ft": 250,
           "heights_in": (26.75, 24.5)}
speeds = {"too_fast": 60, "too_slow": 18, "settled": 44, "chassis_ft_min": 6, "axle_in_min": 189}
stations = {"total": 45, "motor": 10, "gasoline": 34, "water": 44, "drive_out": 45}
motor = {"old_min": 9 * 60 + 54, "new_min": 5 * 60 + 56, "ops": 84}
departments = {"highland_now": 500, "piquette": 18, "highland_before": 150}
piston = {"old_men": 28, "old_hours": 9, "old_units": 175, "walk_hours": 4, "ops_each": 6,
          "new_men": 7, "new_hours": 8, "new_units": 2600}
foundry = {"skilled_pct": 5, "one_op_pct": 95, "learn_days": 2}
radiator = {"tubes": 95, "cores_8h": 1200}
travel = {"piquette_ft": 4000, "now_ft": 300}
total = {"would_need": 200000, "actual": 50000, "cars_day": 4000, "parts": 5000, "special_tools_pct": 10}

# 一、百分之十原则与楼层账
assert tax["wage_cents_hr"] * tax["pct"] // 100 == 5  # 50美分的10%＝5美分
assert tax["stories_new"] - tax["stories_old"] == 25  # 30层对5层，白丢25层租金
# 二、步数账：一万两千人×十步＝十二万步，作者称约50英里，隐含步幅2.2英尺合理
total_steps = steps["employees"] * steps["steps_each"]
assert total_steps == 120000
assert abs(steps["miles_stated"] * 5280 / total_steps - 2.2) < 0.01
# 三、磁电机：20分→13分10秒→7分→5分，总降幅75%
assert magneto["ops"] == 29 and magneto["raise_in"] == 8
assert magneto["old_min"] > magneto["mid_min"] > magneto["raised_min"] > magneto["final_min"]
assert (magneto["old_min"] - magneto["final_min"]) / magneto["old_min"] == 0.75
# 四、底盘：748分→350分→93分，总降幅约8倍；线长250英尺
assert chassis["old_min"] == 748 and chassis["rope_min"] == 350 and chassis["final_min"] == 93
assert 8.0 < chassis["old_min"] / chassis["final_min"] < 8.1
assert chassis["line_ft"] == 250 and chassis["heights_in"] == (26.75, 24.5)
# 五、线速：44介于18与60之间；底盘线6英尺/分＝72英寸/分
assert speeds["too_slow"] < speeds["settled"] < speeds["too_fast"]
assert speeds["chassis_ft_min"] * 12 == 72 and speeds["axle_in_min"] == 189
# 六、四十五工位节点严格递增
assert stations["total"] == 45
assert stations["motor"] < stations["gasoline"] < stations["water"] < stations["drive_out"] == 45
# 七、发动机：594分→356分；八十四道工序
assert motor["old_min"] == 594 and motor["new_min"] == 356 and motor["ops"] == 84
assert motor["new_min"] < motor["old_min"] * 0.6
# 八、部门数：500对18对150
assert departments["highland_now"] == 500 and departments["piquette"] == 18
assert departments["highland_before"] == 150 and departments["highland_now"] > departments["highland_before"]
# 九、活塞杆：旧法每套约3分5秒；走路4/9；新法人均时产约为旧法66.9倍
per_unit_min = Decimal(piston["old_hours"] * 60) / Decimal(piston["old_units"])
assert abs(per_unit_min - Decimal("3.0857")) < Decimal("0.001")  # ≈3分5秒
assert piston["walk_hours"] * 9 == piston["old_hours"] * 4  # 4/9
old_rate = piston["old_units"] / (piston["old_men"] * piston["old_hours"])
new_rate = piston["new_units"] / (piston["new_men"] * piston["new_hours"])
assert 66.8 < new_rate / old_rate < 67.0
assert piston["ops_each"] == 6
# 十、铸造5%+95%＝100%；散热器95管、1200芯/8小时＝150芯/小时
assert foundry["skilled_pct"] + foundry["one_op_pct"] == 100 and foundry["learn_days"] == 2
assert radiator["tubes"] == 95 and radiator["cores_8h"] // 8 == 150
# 十一、气缸行程4000→约300英尺降幅逾九成；铆接一人抵十二人五倍＝60人当量；上漆13秒
assert (travel["piquette_ft"] - travel["now_ft"]) / travel["piquette_ft"] > 0.9
assert 1 * 5 * 12 == 60
# 十二、总账：折算20多万对实有不到5万，比值大于4；日产约4000辆、约5000零件、专用工具约10%
assert total["would_need"] / total["actual"] == 4  # 下限比值（原书为「二十多万」对「不到五万」，实际大于4）
assert total["cars_day"] == 4000 and total["parts"] == 5000 and total["special_tools_pct"] == 10
print("06 verify: 12 assertions passed")
