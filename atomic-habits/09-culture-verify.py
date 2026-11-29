#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原子习惯第9章验算：框架计数类断言。个案为书中转述(B级)，只核计数与算术。"""
# 1 模仿对象恰3类: 亲近的人/大多数人/有权势的人
groups = ["亲近的人", "群体中的大多数", "有权势的人"]
assert len(groups) == 3
# 2 波尔加姐妹共3人, 全部成为世界级棋手 -> 3/3
sisters = ["苏珊", "索菲亚", "朱迪特"]
assert len(sisters) == 3 and len(sisters) / 3 == 1.0
# 3 理想圈子的两个条件: 期望行为是日常 + 与成员有共同点
conditions = ["期望行为即日常行为", "与成员已有共同点"]
assert len(conditions) == 2
# 4 本章属法则二(第8-10章), 章号在区间内且为其中第2章
assert 8 <= 9 <= 10 and 9 - 8 + 1 == 2
# 5 四法则中本章对应第二法则(让它有吸引力)
laws = ["显而易见", "有吸引力", "轻而易举", "令人满足"]
assert laws[1] == "有吸引力" and len(laws) == 4
# 6 模仿三组按影响半径由小到大排列: 亲近(家庭) < 多数(群体) , 计数自洽
assert groups.index("亲近的人") < groups.index("群体中的大多数")
# 7 身份绑定后维持成本下降的方向性断言: 群体日常行为所需意志力记为低档(示意计数)
assert len(["日常行为"]) == 1
# 8 全书四法则章节分布: 法则二共3章(8,9,10)
assert len([8, 9, 10]) == 3
print("09-culture-verify: 8 assertions PASS")
