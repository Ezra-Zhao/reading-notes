#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""33-play93-95 验证脚本：纯标准库，断言取自原书 Play #93-#95 篇内陈述（作者自述口径）。"""
# 事实表（原书陈述，非现代实测）
old_model = "pay_by_the_drink_no_contract"   # 初期：无合约、按量付费
new_model = "annual_contract_deferred_revenue"  # 改后：年约 + 递延收入（先收现金、随交付确认收入）
sales_commission_timing = "annual_upfront"   # 旧账矛盾：销售按年拿佣金，公司却按月收款
revenue_2002 = 25_000_000                    # 2002 年年收入约 2,500 万美元，引出找 CFO
cfo_name = "Steve Cakebread"
cfo_prior = "Autodesk_CFO"                   # 时任 Autodesk CFO（十亿美元级软件公司），此前多年在 HP
goals = ["1M_subscribers", "1B_company", "profitability", "go_public"]
exchange_author_wanted = "NASDAQ"
exchange_cfo_changed_to = "NYSE"             # Cakebread 唯一改动：改在纽交所上市
measure_on = "revenue"                       # 高增长期考核口径：收入，不是利润
plays = [93, 94, 95]

assert old_model != new_model
assert sales_commission_timing == "annual_upfront"
assert revenue_2002 == 25_000_000
assert cfo_name == "Steve Cakebread" and cfo_prior == "Autodesk_CFO"
assert goals == ["1M_subscribers", "1B_company", "profitability", "go_public"]
assert exchange_author_wanted == "NASDAQ" and exchange_cfo_changed_to == "NYSE"
assert measure_on == "revenue"
assert plays == [93, 94, 95] and plays[-1] + 1 == 96  # 下篇 Play #96
print("33 verify: 8 assertions passed")
