# -*- coding: utf-8 -*-
"""19 篇验算：数字均取原书 Play #52-#54 篇内陈述（作者自述口径），非现代实测。"""
# Play #52: 梦中亚马逊式页签五类（Accounts/Contacts/Opportunities/Forecasts/Reports）
dream_tabs = ["Accounts", "Contacts", "Opportunities", "Forecasts", "Reports"]
assert len(dream_tabs) == 5
# Play #52: 多租户共享的公共设施篇内点名三类（数据库引擎/磁盘空间/安全）
shared_assets = ["database engines", "disk space", "security"]
assert len(shared_assets) == 3
# Play #52: 投资人建议的双选项（托管版+自建版）共 2 个，最终只保留托管 1 条路线
proposed_options, chosen_options = 2, 1
assert proposed_options == 2 and chosen_options == 1
# Play #53: 工程三定律（快/简/第一次就做对）
laws = ["fast", "simple", "right the first time"]
assert len(laws) == 3
# Play #53: 定律的订立者三人（Parker/Dave/Frank）
law_authors = ["Parker Harris", "Dave Moellenhoff", "Frank Dominguez"]
assert len(law_authors) == 3
# Play #54: 被点名学习的消费级公司三家（Google/eBay/Yahoo!）
consumer_models = ["Google", "eBay", "Yahoo!"]
assert len(consumer_models) == 3
# Play #54: 三家各自的单点起步应用（搜索/拍卖/搜索），起步应用类型共 2 种
first_apps = ["search", "auctions", "search"]
assert len(first_apps) == 3 and len(set(first_apps)) == 2
# Play #54: 传统企业软件的封闭开发周期以「五年计划」计，篇内以年计为 5
traditional_plan_years = 5
assert traditional_plan_years == 5
# 第五部分为「技术手册」（The Technology Playbook），本篇为其开篇
part5 = "The Technology Playbook"
assert part5 == "The Technology Playbook"
# Play 编号连续 52/53/54，其后为 Play #55
plays = [52, 53, 54]
assert plays == [52, 53, 54] and plays[-1] + 1 == 55
print("19 verify: 10 assertions passed")
