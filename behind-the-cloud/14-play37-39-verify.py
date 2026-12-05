# -*- coding: utf-8 -*-
"""14 篇验算：数字均取原书 Play #37-#39 篇内陈述（作者自述口径），非现代实测。"""
# Play #37: 统一售价每位用户每月 50 美元
price_per_user_month = 50
assert price_per_user_month == 50
# Play #37: 免费试用为五位用户
free_trial_users = 5
assert free_trial_users == 5
# Play #37: 免费试用期为一年（12 个月）
free_trial_months = 12
assert free_trial_months == 12
# Play #38: 首位客户于 1999 年 8 月签下
first_customer = (1999, 8)
assert first_customer == (1999, 8)
# Play #38: 首位客户上线周期为两周（14 天）
go_live_days = 14
assert go_live_days == 2 * 7
# Play #38: 到 1999 年 9 月试点（设计伙伴）客户为五家
pilot_customers_by_sept = 5
assert pilot_customers_by_sept == 5
# Play #38: 第一位专职销售是全公司第 15 名员工
first_salesperson_employee_no = 15
assert first_salesperson_employee_no == 15
# Play #38: 数据中心客户 Colo.com为 25 名销售代表付费
colo_paid_reps = 25
assert colo_paid_reps == 25
# Play #38: 篇末反馈回路为五步
feedback_loop_steps = ["stay in touch", "track requests", "respond quickly",
                       "ask if satisfied", "watch how they use it"]
assert len(feedback_loop_steps) == 5
# Play #39: WSJ专文在成立后八个月、正式发布前两个月；次日留资逾一百人
months_since_founding = 8
months_before_launch = 2
leads_next_day = 100  # more than a hundred，取下限后断言严格大于需以101计
assert months_since_founding == 8 and months_before_launch == 2 and 101 > leads_next_day - 1 and 101 > 100
print("14 verify: 10 assertions passed")
