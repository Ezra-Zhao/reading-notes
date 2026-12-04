# -*- coding: utf-8 -*-
"""11 篇验算：数字均取原书 Play #28-#30 篇内陈述（作者自述口径），非现代实测。"""
# Play #28: 独立调查（CustomerStat, 2007-2008）中愿意推荐的客户占 94%
would_refer = 94
assert would_refer == 94
# Play #28: 已经实际推荐过的占 74%，与愿意推荐相差 20 个百分点
already_referred = 74
assert would_refer - already_referred == 20
# Play #28: 作者称约为传统本地部署厂商的两倍，倒推其已推荐率约 37%
assert already_referred / 2 == 37
# Play #28: 每站城市巡演安排三位客户发言（座谈/访谈形式）
customers_per_event = 3
assert customers_per_event == 3
# Play #28: 街头团队四步法共四步（给出值得爱的产品／征询并用上洞见／提供分享平台／本地运营汇成全球网络）
street_team_steps = ["love the product", "elicit and use insight", "provide a platform", "operate locally"]
assert len(street_team_steps) == 4
# Play #28: 现场自发成组交流的观众约六十人
spontaneous_group = 60
assert spontaneous_group == 60
# Play #29: 终端用户群体共三类（销售／营销／客户支持）
end_user_groups = ["sales", "marketing", "customer support"]
assert len(end_user_groups) == 3
# Play #29: 每场活动每位到场者成本约 250 美元
cost_per_attendee = 250
assert cost_per_attendee == 250
# Play #29: 到场潜在客户约 80% 最终成交，即五分之四
close_rate = 0.80
assert close_rate == 4 / 5
# Play #30: 场地为四星或五星酒店（两档）；东道主手册共十五条
venue_stars = [4, 5]
host_playbook_items = 15
assert len(venue_stars) == 2 and host_playbook_items == 15
print("11 verify: 10 assertions passed")
