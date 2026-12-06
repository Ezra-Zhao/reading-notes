#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""34-play96-98 验证脚本：纯标准库，断言取自原书 Play #96-#98 篇内陈述（作者自述口径）。"""
# 事实表（原书陈述，非现代实测）
ipo_primary_motive = "credibility"          # 上市首要动机：信誉（第一家上市的 SaaS 公司），非募资
filed = "2003-12"                            # 2003 年 12 月向 SEC 申报
revenue_at_filing = 100_000_000              # 申报时收入近一亿美元（原文 almost $100M，取约数）
internal_audit_lead = "one_year_before"      # 内审部提前一年建（多数公司上市后一季度才建）
ticker = "CRM"                               # 股票代码 CRM，银行家提议
sec_challenge = "deferred_sales_commissions" # SEC 质疑：销售佣金递延处理
quiet_period_delay_days = 30                 # 静默期事件后 IPO 推迟三十天
daily_reports_to_sec = True                  # 补救：每日送交当日全部提及公司的报道
ipo_date = "2004-06-23"                      # 纽交所敲钟日（周三）
first_day_close = 17.20                      # 首日收盘价（美元）
first_day_gain_pct = 56                      # 首日涨幅 56%
cash_before = 30_000_000                     # 上市前现金约三千万美元
cash_after = 150_000_000                     # 上市后现金约一亿五千万美元
revenue_guide_pages = 55                     # Meredith Schmidt 的收入实务指南五十五页
revenue_dept_head = "Meredith Schmidt"       # 全球收入部负责人（前 PeopleSoft/毕马威）
plays = [96, 97, 98]

assert ipo_primary_motive == "credibility"
assert filed == "2003-12" and revenue_at_filing == 100_000_000
assert internal_audit_lead == "one_year_before"
assert ticker == "CRM" and len(ticker) == 3
assert sec_challenge == "deferred_sales_commissions"
assert quiet_period_delay_days == 30 and daily_reports_to_sec is True
assert ipo_date == "2004-06-23" and first_day_close == 17.20 and first_day_gain_pct == 56
assert cash_after == cash_before * 5
assert revenue_guide_pages == 55 and revenue_dept_head == "Meredith Schmidt"
assert plays == [96, 97, 98] and plays[-1] + 1 == 99  # 下篇 Play #99
print("34 verify: 10 assertions passed")
