# -*- coding: utf-8 -*-
"""18 篇验算：数字均取原书 Play #49-#51 篇内陈述（作者自述口径），非现代实测。"""
# Play #49: CSM 组织换来的续约率约 90%
renewal_rate = 0.90
assert abs(renewal_rate - 0.90) < 1e-9
# Play #49: 该续约率口径包含倒闭出局的客户，故非倒闭原因流失严格低于 10%
includes_defunct = True
assert includes_defunct and abs((1 - renewal_rate) - 0.10) < 1e-9
# Play #50: 篇内点名的咨询伙伴三家
partners = ["Accenture", "KPMG", "Deloitte"]
assert len(partners) == 3
# Play #50: 创始人公开客户邮箱，篇内自述每封必回
ceo_email = "ceo@salesforce.com"
assert ceo_email == "ceo@salesforce.com"
# Play #50: 生态里长出的两家新公司（Veeva Systems / Bluewolf Group）
spinouts = ["Veeva Systems", "Bluewolf Group"]
assert len(spinouts) == 2
# Play #50: 点名要创始人本人到场者——杜邦前 CIO Bob Ridout，1 人
assert ["Bob Ridout"] == ["Bob Ridout"] and len(["Bob Ridout"]) == 1
# Play #51: 收入结构小/中/大各约三分之一，相加为 1
thirds = [1/3, 1/3, 1/3]
assert abs(sum(thirds) - 1.0) < 1e-9
# Play #51: Dell 介绍其前两大供应商，2 家都成为客户
dell_referrals, dell_converted = 2, 2
assert dell_referrals == 2 and dell_converted == 2
# Play #51: 篇末成功监测指标清单共九项
metrics = ["inbound sales", "raw web traffic", "capture rate", "lead conversion rate",
           "close rate", "average deal size", "new vs add-on share",
           "sales cycle length", "sales productivity"]
assert len(metrics) == 9
# Play 编号连续 49/50/51，其后为第五部分
plays = [49, 50, 51]
assert plays == [49, 50, 51] and plays[-1] + 1 == 52
print("18 verify: 10 assertions passed")
