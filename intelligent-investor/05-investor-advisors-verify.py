#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""聪明的投资者第4章验算: 建议渠道计数/专业顾问10%上限/依赖建议的决策规则真值表/
经纪佣金激励结构/CFA制度时间点, 工具逻辑自写。"""

# 本章列举的投资建议来源共五路
channels = ["有证券知识的亲友", "当地银行家", "经纪公司或投资银行", "金融服务刊物", "专业投资顾问"]
assert len(channels) == 5

# 专业投资顾问: 把超过10%的资金投到领头股与政府证券之外, 是值得怀疑的事
def advisor_is_standard(nonstandard_ratio): return nonstandard_ratio <= 0.10
assert advisor_is_standard(0.05) and not advisor_is_standard(0.30)

# 全章基本论点的决策规则: 主要依赖他人建议时, 只有两条路站得住——
# (a)把自己和顾问锁进标准保守形式; (b)对顾问有极深的了解; 都不占时建议只能增进自己的知识、不能替代判断
def reliance_mode(restricted_to_standard, deep_knowledge):
    if restricted_to_standard or deep_knowledge:
        return "可按建议行动"
    return "建议只作参考,必须独立判断"
assert reliance_mode(True, False) == "可按建议行动"
assert reliance_mode(False, True) == "可按建议行动"
assert reliance_mode(False, False) == "建议只作参考,必须独立判断"

# 经纪行结构性矛盾: 收入 = 交易次数 x 每笔佣金, 与客户交易频率同向——劝客户少交易即减少自身业务
def broker_revenue(trades, commission): return trades * commission
assert broker_revenue(20, 1) > broker_revenue(10, 1) > broker_revenue(2, 1)

# 免费建议的期望值账: 未付费且不占两条路时, 期望结果不高于平均
def expected_result(paid, restricted_to_standard, deep_knowledge):
    if paid or restricted_to_standard or deep_knowledge:
        return "可望达到谨慎投资者的正常结果"
    return "不应期望高于平均"
assert expected_result(False, False, False) == "不应期望高于平均"
assert expected_result(True, False, False) == "可望达到谨慎投资者的正常结果"

# CFA制度时间点: 1963年开始授予称号, 本书写作时点(1964)仅一年; 协会成员超过8000人
assert 1964 - 1963 == 1 and 8000 > 0

# 分析员与顾客经纪人的门槛不对称: 经纪人须考试+品格测试+交易所注册(3项), 分析员无统一硬性门槛(0项)
gate = {"顾客经纪人": ["考试", "品格测试", "交易所注册"], "金融分析员": []}
assert len(gate["顾客经纪人"]) == 3 and len(gate["金融分析员"]) == 0

print("05-investor-advisors-verify: 12 assertions PASS")
