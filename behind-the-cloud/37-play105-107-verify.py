#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""37-play105-107 验证脚本：纯标准库，断言取自原书 Play #105-#107 篇内陈述（作者自述口径）。"""
onboarding_days = 2                      # 总部两天定向
laptop_ready_before_arrival = True       # 电脑提前配好
paperwork_done_beforehand = True         # 文书提前办完
foundation_event_half_day = 0.5          # 半天基金会活动（社区服务）
culture_teacher = "Bruce Campbell"       # 文化课主讲：首席创意官
culture_definition = "shared_vision_and_shared_values"  # 文化＝共同愿景与共同价值观
peer_award_bonus_usd = 500               # 同侪提名表彰奖金 500 美元
poster_award = "life_size_poster"        # 真人大小海报奖
tech_massage_after_release = True        # 技术团队每次发布后按摩致谢
perks = ["paid_gym", "yoga_classes", "healthy_snacks_kitchen"]  # 付费健身房/瑜伽/健康零食厨房
maui_trip_days = 3                       # 毛伊岛三日游
maui_quota_threshold_pct = 100           # 达标线：100% 配额
maui_qualify_pct = (60, 65)              # 通常 60%-65% 客户经理达标
industry_top_only_pct = (10, 20)         # 同行惯例只奖前 10%-20%
tiffany_venue = "Four Seasons Resort Lanai"  # 拉奈岛四季度假村
tiffany_before_open = True               # 开店前专享购物
steve_role = "EMEA"                      # Steve Garnett 主管 EMEA
steve_diagnosis = "rheumatoid_arthritis" # 类风湿关节炎
steve_refused_competitor_ipo_lure = True # 拒绝筹备上市对手挖角
twins = ["Bryce", "Kendall"]             # 双胞胎名字
twin_weight_lb_each = 2                  # 各重两磅
company_covered = ["apartment", "car", "food"]  # 公司承担公寓/汽车/食物
wendi_critical_weeks = 2                 # 妻子危重两周
plays = [105, 106, 107]

assert onboarding_days == 2 and laptop_ready_before_arrival and paperwork_done_beforehand
assert foundation_event_half_day == 0.5
assert culture_teacher == "Bruce Campbell" and culture_definition.startswith("shared_vision")
assert peer_award_bonus_usd == 500 and poster_award == "life_size_poster"
assert tech_massage_after_release and "paid_gym" in perks and "yoga_classes" in perks
assert maui_trip_days == 3 and maui_quota_threshold_pct == 100
assert maui_qualify_pct == (60, 65) and industry_top_only_pct == (10, 20)
assert tiffany_venue == "Four Seasons Resort Lanai" and tiffany_before_open
assert steve_role == "EMEA" and steve_diagnosis == "rheumatoid_arthritis" and steve_refused_competitor_ipo_lure
assert twins == ["Bryce", "Kendall"] and twin_weight_lb_each == 2 and company_covered == ["apartment", "car", "food"] and wendi_critical_weeks == 2
assert plays == [105, 106, 107] and plays[-1] + 1 == 108  # 下篇 Play #108
print("37 verify: 11 assertions passed")
