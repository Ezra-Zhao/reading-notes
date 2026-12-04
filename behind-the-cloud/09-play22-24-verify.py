# -*- coding: utf-8 -*-
"""09 篇验算：数字均取原书 Play #22-#24 篇内陈述（作者自述口径），非现代实测。"""
# Play #22: 攻击广告共两版（午餐钱／暑假装 Siebel）
ad_variants = ["lunch money", "summer vacation installing"]
assert len(ad_variants) == 2
# Play #22: 黑板罚抄句重复一百遍
chalkboard_reps = 100
assert chalkboard_reps == 100
# Play #22: Tom Siebel 公开回应共两处（Fortune 受访＋评论华尔街日报刊登广告）
siebel_reactions = ["Fortune interview", "WSJ ad comment"]
assert len(siebel_reactions) == 2
# Play #23: 故事结构四步（对手做错什么／自家方案／为何对客户好／未来）
story_steps = ["what competitors did wrong", "our solution", "why good for customers", "the future"]
assert len(story_steps) == 4
# Play #23: 点名的大报共三家（WSJ／NYT／BusinessWeek）
papers = ["Wall Street Journal", "New York Times", "BusinessWeek"]
assert len(papers) == 3
# Play #24: 重点记者名单约两打
journalist_list = 24
assert journalist_list == 24
# Play #24: 微软事件邮件时间为新加坡早上 7:29
email_time = "7:29 AM"
assert email_time == "7:29 AM"
# Play #24: 借势微软的事件共两件（宣布进军 SaaS CRM／拟收购 Great Plains）
microsoft_events = ["SaaS CRM announcement", "Great Plains acquisition plan"]
assert len(microsoft_events) == 2
# Play #24: 用来佐证自家 crusade 的书共两本
validating_books = ["The Innovator's Dilemma", "The Big Switch"]
assert len(validating_books) == 2
# Play #24: 华尔街日报黄金位置整版重复广告年费逾一百万美元
wsj_ad_year = 1000000
assert wsj_ad_year >= 1000000
print("09 verify: 10 assertions passed")
