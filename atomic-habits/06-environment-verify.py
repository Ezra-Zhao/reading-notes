#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原子习惯第6章验算：餐厅实验算术 + 感官/范例计数。数字为书中转述(B级)，只核算术。"""
from decimal import Decimal

# 1 餐厅实验: 汽水 -11.4%, 瓶装水 +25.8% (为期6个月研究, 3个月后数据)
assert Decimal("11.4") > 0 and Decimal("25.8") > 0
# 2 两者相对摆动合计: 25.8 + 11.4 = 37.2 个百分点
assert Decimal("25.8") + Decimal("11.4") == Decimal("37.2")
# 3 勒温方程式提出于1936年; 史腾冲动购买1952年, 相隔16年
assert 1952 - 1936 == 16
# 4 可口可乐45%销量来自端架 -> 其余渠道占55%
assert Decimal("100") - Decimal("45") == Decimal("55")
# 5 感觉受器约1100万, 近1000万供视觉 -> 约90.9%
assert abs(1000 / 1100 - 0.909) < 0.001
# 6 荷兰住户用电少30% -> 用量为邻居的70%
assert Decimal("100") - Decimal("30") == Decimal("70")
# 7 机场苍蝇贴纸省8%清洁费 -> 清洁费降为原来的92%
assert Decimal("100") - Decimal("8") == Decimal("92")
# 8 环境改造范例4个: 吃药/吉他/感谢函/喝水
env_examples = ["药罐放水龙头旁", "吉他立客厅中央", "文具摆书桌", "水瓶分置各处"]
assert len(env_examples) == 4
print("06-environment-verify: 8 assertions PASS")
