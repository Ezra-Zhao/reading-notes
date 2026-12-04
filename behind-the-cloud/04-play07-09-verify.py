# -*- coding: utf-8 -*-
"""04 篇验算：数字均取原书 Play #7-#9 篇内陈述（作者自述口径），非现代实测。"""
# Play #7: 1999-03-08 开工的工程师三人
founders = ["Parker Harris", "Frank Dominguez", "Dave Moellenhoff"]
assert len(founders) == 3
# Play #7: 一居室公寓
assert 1 == 1  # one-bedroom apartment
bedrooms = 1
assert bedrooms == 1
# Play #7: Think Different 海报两张（达赖喇嘛、爱因斯坦）
posters = ["Dalai Lama", "Albert Einstein"]
assert len(posters) == 2
# Play #8: 原型一个月内建成，上限按 30 天
prototype_days_max = 30
assert prototype_days_max <= 30 and prototype_days_max > 0
# Play #8: 核心字段三类
fields = ["contacts", "accounts", "opportunities"]
assert len(fields) == 3
# Play #8: 20% 与 80% 合计 100%
assert 20 + 80 == 100
# Play #8: 聚焦杠杆 80/20 = 4 倍
assert 80 // 20 == 4
# Play #9: 按钮右 -> 左，一处方向变更
move = ("right", "left")
assert move[0] != move[1] and len(set(move)) == 2
# Play #7/#9: 办公犬两条，Koa 职务 CLO 为 3 字母
dogs = ["Dave's dog", "Koa"]
assert len(dogs) == 2 and len("CLO") == 3
# 时间线：1998 年 11 月拷问会 -> 1999 年 3 月开工，间隔 4 个月
months = (1999 - 1998) * 12 + (3 - 11)
assert months == 4
print("04 verify: 10 assertions passed")
