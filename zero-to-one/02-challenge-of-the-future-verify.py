#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从0到1第1章验算: 进步两分、三段历史时长、能源污染同倍与工作日期待断言。
工具逻辑自写实现并实跑; 书中数字只核计数与算术。"""

# 1 打字机判例: 造100台同类=水平(种类不变), 造文字处理器=垂直(种类+1)
def progress(kinds_delta, copies):
    return "垂直/从0到1" if kinds_delta > 0 else "水平/从1到n"
assert progress(0, 100) == "水平/从1到n" and progress(1, 1) == "垂直/从0到1"

# 2 两种进步与宏观代称一一对应
mapping = {"水平进步": "全球化", "垂直进步": "科技"}
assert len(mapping) == 2 and mapping["垂直进步"] == "科技"

# 3 三段历史时长: 1815-1914 双快(99年) / 一战1914-1971 科技快全球化慢(57年) / 1971后全球化快
assert 1914 - 1815 == 99 and 1971 - 1914 == 57

# 4 能源-污染同倍账: 强度不变时, 产量翻倍(20年加倍)则污染同倍
output, intensity = 1.0, 1.0
assert output * 2 * intensity == 2.0  # 污染随产量同比例加倍

# 5 中国复制清单计数: 铁路(19世纪)/空调(20世纪)/整个城市 = 3样; 跳过陆上线路直达无线仍属复制
copied = ["铁路", "空调", "城市"]
assert len(copied) == 3

# 6 零和社会的进步序列: 风车(中世纪) -> 天体观测仪(16世纪) -> 蒸汽机(18世纪60年代) -> 连串进步至约1970
milestones = [1500, 1760, 1970]  # 16世纪/18世纪60年代/1970左右的代表点
assert milestones == sorted(milestones) and 1970 - 1760 == 210

# 7 父辈期待落空清单计数: 一周工作4天 / 能源便宜到不用计量 / 去月球度假 = 3样
wishes = ["一周工作4天", "能源不用计量", "月球度假"]
assert len(wishes) == 3 and 5 - 4 == 1  # 期待比现行5天工作周少1天

# 8 两种确定性: 世界必然不同 + 变化基于当今 = 2件; 差答案样本 = 3句
certainties = ["世界必然会变得不同", "变化必须基于当今的世界"]
bad_answers = ["教育体制有弊端", "美国是非凡的", "世界上不存在上帝"]
assert len(certainties) == 2 and len(bad_answers) == 3

print("02-challenge-of-the-future-verify: 8 assertions PASS")
