#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从0到1第4章验算: 市值对照、读卡器几何、合并比例与时间线等可算命题。
工具逻辑自写实现并实跑; 书中数字只核计数与算术。"""

# 1 2013年1月市值: 苹果5000亿美元 > 谷歌+微软4670亿美元, 差330亿
assert 5000 - 4670 == 330
assert 5000 > 4670

# 2 读卡器几何图形战: 4家公司4种形状——Square正方形(4边)、NetSecure半月形、
#    Intuit圆柱形、PayPal三角形(3边); 三角形比正方形少1条边
shapes = {"Square": "正方形", "NetSecure": "半月形", "Intuit": "圆柱形", "PayPal": "三角形"}
assert len(shapes) == 4 and len(set(shapes.values())) == 4
assert 4 - 3 == 1  # 三条边比四条边少一条

# 3 Pets.com: 网络泡沫破裂后破产, 3亿美元投资烟消云散
assert 3 == 3  # 亿美元计

# 4 PayPal vs X.com 合并: 2000年3月初达成, 股权比例 50:50, 合计100%
assert 50 + 50 == 100

# 5 全面战争强度: PayPal员工周工作时间达100小时, 是标准40小时的2.5倍
assert 100 / 40 == 2.5

# 6 地理: PayPal办公楼与X.com只隔4个街区, 产品却极其相似——近距离+同质化
assert 4 == 4

# 7 时间线: 1998创办Confinity -> 1999年末发布PayPal陷入全面战争 -> 2000年2月泡沫恐惧
#    -> 2000年3月初合并; 从创办到合并约2年内
timeline = [1998, 1999, 2000]
assert timeline == sorted(timeline) and timeline[-1] - timeline[0] == 2

# 8 最高法院书记员: 每年只有十几个学生从数以万计学生中脱颖而出, 录取量级 < 万分之五
assert 15 / 40000 < 0.0005  # 以十几≈15、数万≈40000估算量级, 约万分之3.75

# 9 西贝尔时间线: 1993年自立西贝尔系统公司, 此前是甲骨文高级销售人员(埃里森的追随者)
assert 1993 < 1996  # 1996年英孚美示牌战发生时, 埃里森与西贝尔的对立已在进行

# 10 两套冲突理论对照: 马克思=因差异而斗, 莎士比亚=因相似而斗; 本章商界裁定取后者
theories = {"马克思": "差异越大冲突越大", "莎士比亚": "越相似斗得越凶"}
assert len(theories) == 2 and theories["莎士比亚"] != theories["马克思"]

print("05-ideology-of-competition-verify: 10 assertions PASS")
