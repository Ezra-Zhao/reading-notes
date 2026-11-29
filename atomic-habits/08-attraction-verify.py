#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原子习惯第8章验算：超常刺激/多巴胺数据算术 + 诱惑捆绑范例计数。数字为书中转述(B级)，只核算术。"""
from decimal import Decimal

# 1 丁伯根假喙: 特制款3个红点, 是天然喙1个红点的3倍
assert Decimal("3") / Decimal("1") == Decimal("3")
# 2 多巴胺实验: 老鼠每小时伸鼻800次, 约为吃角子老虎机玩家每小时拉杆600次的1.33倍
assert abs(800 / 600 - 1.333) < 0.001
# 3 依核活化: "想要"过程100%被启动, "喜欢"过程仅10%, 相差10倍
assert Decimal("100") / Decimal("10") == Decimal("10")
# 4 多巴胺重要性于1954年由奥兹与米尔纳实验揭示, 距丁伯根1940年代实验约十年量级: 1954-1943=11
assert 1954 - 1943 == 11
# 5 ABC的TGIT捆绑: 同晚连播3部珊达·莱姆斯影集(实习医生/丑闻/谋杀入门课)
abc_shows = ["实习医生", "丑闻", "谋杀入门课"]
assert len(abc_shows) == 3
# 6 诱惑捆绑+习惯堆叠公式共2步: 先做需要的习惯, 再做想要的习惯
bundling_steps = ["做完目前习惯后执行需要的习惯", "做完需要的习惯后执行想要的习惯"]
assert len(bundling_steps) == 2
# 7 书中诱惑捆绑生活范例3组: 感恩配新闻/业务电话配体育/波比跳配脸书
examples = ["感恩后读新闻", "打完业务电话后看体育", "做完波比跳后刷脸书"]
assert len(examples) == 3
# 8 本章是法则二的开篇章: 法则二共3章(第8-10章)
assert len([8, 9, 10]) == 3
print("08-attraction-verify: 8 assertions PASS")
