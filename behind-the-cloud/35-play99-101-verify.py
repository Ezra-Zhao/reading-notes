#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""35-play99-101 验证脚本：纯标准库，断言取自原书 Play #99-#101 篇内陈述（作者自述口径）。"""
# 事实表（原书陈述，非现代实测）
sox_adviser_spend_multiplier = 2            # 萨班斯合规使外部顾问开支翻倍
ken_juster_former_role = "undersecretary_of_commerce"  # Ken Juster：前美国商务部副部长
planning_horizon_years = 3                  # 框文 Think Three Years Out：往前看三年
revenue_when_criticized = 250_000_000       # 收入 2.5 亿美元时被批营销花太多
revenue_near = 1_000_000_000                # 后来收入近 10 亿美元
revenue_target_thinking = 10_000_000_000    # 当时想的是通往 100 亿美元
v2mom = ["Vision", "Values", "Methods", "Obstacles", "Measures"]  # V2MOM 五格
ellison_five_year_plan = None               # Ellison 答：没有五年计划
first_v2mom_date = "1999-04-12"             # 首份 V2MOM 日期
first_v2mom_medium = "american_express_envelope"  # 写在美国运通大信封上
first_v2mom_returned = "ipo_day_framed"     # Parker 装框保存、IPO 当天送还
first_v2mom_obstacles = 2                   # 障碍两项：开发者、产品经理/商务拓展
first_v2mom_methods = 6                     # 方法六步
first_v2mom_measures = 5                    # 衡量五项
rewrite_cycle_months = 6                    # 每六个月重写一次
managers_meeting_officers = 250             # 全球经理会 250 名高管
managers_meeting_teams = 15                 # 分 15 组研讨
ideaexchange_feedback = "over_half_in_two_weeks"  # 两周内过半员工反馈
vision_years = [1999, 2002, 2004, 2006, 2009]     # 书中列出的愿景语句年份
plays = [99, 100, 101]

assert sox_adviser_spend_multiplier == 2
assert ken_juster_former_role == "undersecretary_of_commerce"
assert planning_horizon_years == 3 and revenue_target_thinking == revenue_near * 10
assert v2mom == ["Vision", "Values", "Methods", "Obstacles", "Measures"] and len(v2mom) == 5
assert ellison_five_year_plan is None
assert first_v2mom_date == "1999-04-12" and first_v2mom_medium == "american_express_envelope" and first_v2mom_returned == "ipo_day_framed"
assert first_v2mom_obstacles == 2 and first_v2mom_methods == 6 and first_v2mom_measures == 5
assert rewrite_cycle_months == 6
assert managers_meeting_officers == 250 and managers_meeting_teams == 15
assert ideaexchange_feedback == "over_half_in_two_weeks" and vision_years == [1999, 2002, 2004, 2006, 2009]
assert plays == [99, 100, 101] and plays[-1] + 1 == 102  # 下篇 Play #102
print("35 verify: 11 assertions passed")
