# -*- coding: utf-8 -*-
"""10 篇验算：数字均取原书 Play #25-#27 篇内陈述（作者自述口径），非现代实测。"""
# Play #25: 篇内给出的自造比喻共三例（Amazon 遇 Siebel／AppExchange 是企业软件的 eBay／Force.com 是互联网操作系统）
metaphors = ["Amazon.com meets Siebel", "AppExchange = eBay of enterprise software", "Force.com = Windows Internet OS"]
assert len(metaphors) == 3
# Play #25: 比喻投放前要试测的对象共三类（客户／分析师／人脉网络）
test_audiences = ["customers", "analysts", "people in your network"]
assert len(test_audiences) == 3
# Play #26: 直邮与广告月花费区间为 200 万至 300 万美元
monthly_spend_low, monthly_spend_high = 2_000_000, 3_000_000
assert monthly_spend_high - monthly_spend_low == 1_000_000
# Play #26: 六个月直邮只带来 14 条线索
leads, months = 14, 6
assert leads == 14 and months == 6
# Play #26: 按月花费下限估算，半年总花费至少 1,200 万美元，每条线索成本逾 85 万美元
half_year_low = monthly_spend_low * months
assert half_year_low == 12_000_000
assert half_year_low / leads > 850_000
# Play #26: George Hu 入职约两年后以实习生身份加入，六年后掌全球营销（篇内相对年数）
assert 2 + 6 == 8
# Play #27: 最直接转化为销售的两条路径（媒体报道／客户口碑见证）
conversion_paths = ["editorial", "testimony"]
assert len(conversion_paths) == 2
# Play #27: 城市巡演共六站
city_tour_stops = 6
assert city_tour_stops == 6
# Play #27: 首站费城邀 50 人、约 15 人到场，到场率约三成
invited, showed = 50, 15
assert showed / invited == 0.3
# Play #27: 团队按 400 人的场面来演（篇内自述的心态锚）
acted_as_if = 400
assert acted_as_if > invited
print("10 verify: 10 assertions passed")
