#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从0到1前言验算: 人名-事业对照、进步两分、成书时间线与身份计数断言。
工具逻辑自写实现并实跑; 书中数字只核计数与算术。"""

# 1 三位"下一个不会再"对照: 盖茨-操作系统 / 佩奇与布林-搜索引擎 / 扎克伯格-社交网络
pairs = {"比尔·盖茨": "操作系统", "拉里·佩奇": "搜索引擎", "谢尔盖·布林": "搜索引擎", "马克·扎克伯格": "社交网络"}
assert len(pairs) == 4 and len(set(pairs.values())) == 3

# 2 两种改变: 从1到n是增添同类(数量变), 从0到1是诞生新事物(种类+1)
kinds_before, copies = 1, 100
horizontal = (kinds_before, copies)          # 种类不变, 数量变100
vertical = (kinds_before + 1, 1)             # 种类+1
assert horizontal[0] == 1 and horizontal[1] == 100 and vertical[0] == 2

# 3 成书时间线: 2012年斯坦福开课 -> 2014年英文版成书, 间隔2年; 中译本2015年
assert 2014 - 2012 == 2 and 2015 - 2014 == 1

# 4 作者双重身份: 创始人2家(PayPal/帕兰提尔) + 投资人(上百家, 点名Facebook/SpaceX 2家)
founder = ["PayPal", "帕兰提尔"]
invested_named = ["Facebook", "太空探索技术公司"]
assert len(founder) == 2 and len(invested_named) == 2

# 5 危机对照年份: 书中以2008年危机为"更糟"的标尺
assert 2008 < 2012  # 危机在开课之前, 是回望的标尺而非预言

# 6 全书结构: 前言 + 14章 + 结语 = 16个单元(拆书计划基数)
assert 1 + 14 + 1 == 16

print("01-preface-verify: 6 assertions PASS")
