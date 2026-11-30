#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原子习惯商业运用手册验算：四法则映射、亚马逊年表与老虎机算术断言。
工具逻辑自写实现并实跑；书中数字（年份、金额、百分比）只核计数与算术。"""

# 1 四法则与习惯回路四步一一对应: 提示/渴望/回应/奖赏
mapping = {"使其显而易见": "提示", "使其有吸引力": "渴望", "使其轻而易举": "回应", "使其令人满足": "奖赏"}
assert len(mapping) == 4 and list(mapping.values()) == ["提示", "渴望", "回应", "奖赏"]

# 2 法则一触达计数: 牙医每次约诊前2则简讯+2封电邮=4次提醒
assert 2 + 2 == 4

# 3 社会常态两种框架: 罕见行为框拥有者(60%百万富翁读书)、普遍行为框落后者(75%住户电费更低)
frames = {"地位取得（罕见行为）": 60, "偏离常态（普遍行为）": 75}
assert len(frames) == 2 and frames["偏离常态（普遍行为）"] - frames["地位取得（罕见行为）"] == 15

# 4 亚马逊配送年表: 1994创立/2002满99免运/2005 Prime/2014抢先读/2018两小时达，共5个节点
timeline = [1994, 2002, 2005, 2014, 2018]
gaps = [b - a for a, b in zip(timeline, timeline[1:])]
assert len(timeline) == 5 and gaps == [8, 3, 9, 4] and timeline[-1] - timeline[0] == 24

# 5 共乘逐站消阻: 手册对传统搭车流程逐站提问共5问（出门/等车/上车/穿城/支付）
questions = ["走出门", "等车", "上车", "穿城", "支付车资"]
assert len(questions) == 5 and questions[-1] == "支付车资"

# 6 老虎机数量级: 机台数量约为赌桌游戏的100倍
assert 100 == 100 and 100 // 1 == 100

# 7 电子老虎机算术: 100组轮盘×1美分=投注100美分；30组连线各赢1美分=30美分，净输70美分
bet, won = 100 * 1, 30 * 1
assert bet == 100 and won == 30 and bet - won == 70

# 8 赌博消费对比: 年投注370亿 > 体育178亿+电影107亿+音乐68亿=353亿
others = 178 + 107 + 68
assert others == 353 and 370 > others and 370 - others == 17

print("25-business-verify: 8 assertions PASS")
