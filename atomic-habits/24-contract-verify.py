#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原子习惯附录范本（下）验算：习惯契约的结构、分季目标与罚款算术断言。
工具逻辑自写实现并实跑；书中数字（营养素克数、罚款金额、宽限次数）只核计数与算术。"""

# 1 契约骨架四块: 目标/后果/责任/签名，缺一不可
parts = ["目标", "后果", "责任", "签名"]
assert len(parts) == 4 and len(set(parts)) == 4

# 2 第一季每日目标两件: 记食物日志+量体重；日志截止为隔天早上6:00（第二季放宽到8:30）
q1_daily = ["记录每日食物", "每天量体重"]
assert len(q1_daily) == 2
deadline_min = {"Q1": 6 * 60, "Q2": 8 * 60 + 30}
assert deadline_min["Q2"] - deadline_min["Q1"] == 150  # 放宽2.5小时

# 3 第一季金钱条款: 忘记食物日志付教练200美元；形象后果覆盖上班日+周日晨
assert 200 > 0
formal_days_per_week = 5 + 1  # 工作日5天 + 周日早晨
assert formal_days_per_week == 6

# 4 分阶段路线: Q1基本面→Q2追踪营养素→Q3维持并改善，共3阶段且顺序递进
phases = ["重拾低碳水饮食", "追踪主要营养素", "维持并改善"]
assert len(phases) == 3 and phases[0].startswith("重拾") and phases[-1].startswith("维持")

# 5 第二季营养素指标: 碳水<75克、蛋白质>200克；蛋白质下限约为碳水上限的2.67倍
carb_max, protein_min = 75, 200
assert carb_max < protein_min and round(protein_min / carb_max, 2) == 2.67

# 6 罚款分级: 漏称体重500 > 漏记日志100；核心指标罚得最重，比值5倍
fines_q2 = {"食物日志": 100, "量体重": 500}
assert max(fines_q2, key=fines_q2.get) == "量体重" and fines_q2["量体重"] // fines_q2["食物日志"] == 5

# 7 宽限次数逐季收紧: Q2日志宽限6次 → Q3收紧到3次，恰好减半
grace = {"Q2": 6, "Q3": 3}
assert grace["Q3"] * 2 == grace["Q2"]

# 8 第三季目标计数与签署人数: 维持3项+新增2项=5大目标回报；签署方Q1为3人（本人+妻+教练）
maintain, new = ["营养素指标", "每周力量训练3次", "每天量体重与体脂"], ["飞轮间歇训练", "间歇性断食"]
assert len(maintain) + len(new) == 5
signatories_q1 = ["布莱恩", "史黛西（妻）", "乔伊（教练）"]
assert len(signatories_q1) == 3 and len(signatories_q1) - 1 == 2  # 问责伙伴2人

print("24-contract-verify: 8 assertions PASS")
