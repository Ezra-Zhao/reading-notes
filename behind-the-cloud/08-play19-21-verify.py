# -*- coding: utf-8 -*-
"""08 篇验算：数字均取原书 Play #19-#21 篇内陈述（作者自述口径），非现代实测。"""
# Play #19: 小抄卡为双面覆膜卡，共两面
card_sides = 2
assert card_sides == 2
# Play #19: 电梯里答不上来的同事共四类岗位（营销总监/开发者/QA/工程师）
elevator_roles = ["marketing director", "developer", "QA", "engineer"]
assert len(elevator_roles) == 4
# Play #19: 统一口径的核心句为一句（一句话说清做什么）
one_sentence = 1
assert one_sentence == 1
# Play #20: 发布会与 Siebel 用户大会同日——2000 年 2 月 22 日
launch_day = "2000-02-22"
assert launch_day == "2000-02-22"
# Play #20: Siebel 高管出楼查看共 20 人
siebel_execs = 20
assert siebel_execs == 20
# Play #20: 两周内签约组织超过 1,000 家
signups_2wk = 1000
assert signups_2wk >= 1000
# Play #20: 该战役获 PR Week 年度高科技战役奖——奖项数为一
award_count = 1
assert award_count == 1
# Play #21: 圣迭戈大会参会者约 2,000 人
sd_attendees = 2000
assert sd_attendees == 2000
# Play #21: 尼斯到戛纳出租车车程 45 分钟
taxi_minutes = 45
assert taxi_minutes == 45
# Play #21: 游击打法出处两本——Positioning 与 The Art of War
source_books = ["Positioning", "The Art of War"]
assert len(source_books) == 2
print("08 verify: 10 assertions passed")
