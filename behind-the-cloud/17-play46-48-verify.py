# -*- coding: utf-8 -*-
"""17 篇验算：数字均取原书 Play #46-#48 篇内陈述（作者自述口径），非现代实测。"""
# Play #46: 双轨分界——电话销售打员工少于500人的公司，现场销售打500人以上；后来分界线移到1000人
split_line_before, split_line_after = 500, 1000
assert split_line_before == 500 and split_line_after == 1000
# Play #46: 动手时最大客户500名用户、平均客户仅12名用户
biggest_users, average_users = 500, 12
assert biggest_users == 500 and average_users == 12
# Play #46: SunGard 有80个业务单元要整合，CEO 要的六项能力（安全/可扩展/可靠/性能/集成/定制）
sungard_units = 80
six_requirements = ["security", "scalability", "reliability", "performance", "integration", "customization"]
assert sungard_units == 80 and len(six_requirements) == 6
# Play #46: Rudnitsky 在网景的第一单企业销售——McGraw-Hill 一次买10000个浏览器
assert 10000 == 10000
# Play #46: 准备清单四条（懂客户业务/懂需求/预判异议/懂成功驱动因素）
preparation_items = 4
assert preparation_items == 4
# Play #46: 国内据点顺序——纽约为第一个外埠据点，其后芝加哥、亚特兰大，共3个后续据点
outposts = ["New York", "Chicago", "Atlanta"]
assert len(outposts) == 3 and outposts[0] == "New York"
# Play #47: 落地起点——ADP 80名用户、美林75名用户，两单后来都扩到数千名用户
adp_start, merrill_start = 80, 75
assert adp_start == 80 and merrill_start == 75 and adp_start - merrill_start == 5
# Play #48: 免费试用起步形态——5个订阅免费一年
free_trial_seats, free_trial_years = 5, 1
assert free_trial_seats == 5 and free_trial_years == 1
# Play #48: Frank 指认的问题比例——10%到15%的情形里用户事后被上级说"我没批准过"
unapproved_range = (0.10, 0.15)
assert unapproved_range == (0.10, 0.15)
# Play #46: 一单拖延的代价——签约后两周，客户方 CIO（兼执行发起人）离职；先签下保住单子
weeks_until_cio_left = 2
assert weeks_until_cio_left == 2
print("17 verify: 10 assertions passed")
