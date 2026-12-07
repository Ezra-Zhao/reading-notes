#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""39-play111 验证脚本：纯标准库，断言取自原书 Play #111 篇内陈述（作者自述与所引机构口径）。"""
# 事实表（原书陈述，非现代实测）
opening_book = "The Innovator's Dilemma"      # 开篇所引：克里斯坦森《创新者的窘境》
disruption_examples = ["Intel microprocessor", "Nucor scrap steel"]  # 英特尔微处理器／纽柯废钢重炼
founding = {"year": 1999, "developers": 3, "datacenter": "bedroom closet"}  # 1999 年、三名开发者、衣柜机房
model_111 = ["1% equity", "1% time", "1% product"]  # 1-1-1：股权／时间／产品
model_111_totals = {"grants_usd": 14_000_000, "nonprofits": 6000, "hours": 150_000}  # 1400 万美元／逾六千家／逾十五万小时（逾值按下限记）
ten_years_later = {"employees": "thousands", "revenue_usd": 1_000_000_000}  # 几千名员工／年收入逾十亿美元（逾值按下限记）
gartner = {"now_usd": 46_400_000_000, "by_2013_usd": 150_100_000_000}  # Gartner：464 亿 -> 2013 年 1501 亿美元
idc = {"providers": 1000, "invested_usd": 33_000_000_000, "saas_growth_multiple": 2}  # IDC：逾一千家／逾 330 亿美元／SaaS 增速两倍
crisis_growth = {"2008Q4": 34, "2009Q1": 23}  # 危机季度同比增速 34%／23%
einstein_rules = ["simplicity from clutter", "harmony from discord", "opportunity in difficulty"]  # 爱因斯坦工作三规则
play_number = 111
total_plays = 111

assert opening_book.startswith("The Innovator") and len(disruption_examples) == 2
assert founding["year"] == 1999 and founding["developers"] == 3 and "closet" in founding["datacenter"]
assert model_111 == ["1% equity", "1% time", "1% product"]
assert model_111_totals == {"grants_usd": 14_000_000, "nonprofits": 6000, "hours": 150_000}
assert ten_years_later["revenue_usd"] == 1_000_000_000 and ten_years_later["employees"] == "thousands"
assert gartner["by_2013_usd"] > gartner["now_usd"] * 3
assert idc["providers"] == 1000 and idc["invested_usd"] == 33_000_000_000 and idc["saas_growth_multiple"] == 2
assert crisis_growth == {"2008Q4": 34, "2009Q1": 23}
assert len(einstein_rules) == 3 and "opportunity" in einstein_rules[2]
assert play_number == total_plays == 111  # 本则即全书最后一则
print("39 verify: 10 assertions passed")
