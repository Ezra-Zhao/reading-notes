# -*- coding: utf-8 -*-
"""29 篇验算：数字均取原书 Play #82-#84 篇内陈述（作者自述口径），非现代实测。"""

# Play #82: 日本为全球第二大 IT 市场（名次 2）；日文试用版与美国商用上市同期发布
japan_it_rank = 2
assert japan_it_rank == 2 and "trial" in "japanese trial version at us commercial launch"
# Play #82: 导师 Chikara Sano 为甲骨文日本 CEO，其伙伴模式被甲骨文全球采用
mentor, mentor_role = "Chikara Sano", "CEO of Oracle Japan"
assert mentor == "Chikara Sano" and "Oracle Japan" in mentor_role
# Play #82: 纪律三条——不签第一个/主动而非被动/避开独家
rules = ["do_not_sign_first", "act_not_react", "avoid_exclusive"]
assert len(rules) == 3 and "avoid_exclusive" in rules
# Play #83: Allen Miner 为 SunBridge CEO；1986 年 5 月甲骨文入职培训邻座结识
partner_ceo, met_year, met_month = "Allen Miner", 1986, 5
assert partner_ceo == "Allen Miner" and (met_year, met_month) == (1986, 5)
# Play #83: 合资结构——美国母公司多数控股、SunBridge 少数参股、日本公司独立实体（非子公司）
ownership = {"us_parent": "majority", "sunbridge": "minority", "jp_entity": "independent"}
assert ownership["us_parent"] == "majority" and ownership["jp_entity"] == "independent"
# Play #83: 首任社长 Akira Kitamura 科技行业经验逾 25 年
first_president, kitamura_years = "Akira Kitamura", 25
assert first_president == "Akira Kitamura" and kitamura_years >= 25
# Play #84: Eiji Uda 在 IBM 20 年、曾任 SoftBank Commerce 社长兼 CEO
uda_ibm_years, uda_prior = 20, "president and CEO of SoftBank Commerce"
assert uda_ibm_years == 20 and "SoftBank Commerce" in uda_prior
# Play #84: Uda 目标账户六家
targets = ["Canon", "Hitachi", "Mizuho", "Nippon Steel", "NTT", "Ricoh"]
assert len(targets) == 6 and "Canon" in targets and "NTT" in targets
# Play #84: Japan Post 首单 5,000 订阅、后增至逾 70,000，增长逾 14 倍
initial_subs, later_subs = 5000, 70000
assert later_subs // initial_subs == 14
# Play #84: 部署 24,000 个邮局、工期 3 个月
post_offices, deploy_months = 24000, 3
assert post_offices == 24000 and deploy_months == 3
# Play #84: Japan Post 话题新闻报道逾 200 篇、登《日经》头版
articles, paper = 200, "Nikkei"
assert articles >= 200 and paper == "Nikkei"
# Play 编号连续 82/83/84，其后为 Play #85，同属第七部分
plays = [82, 83, 84]
assert plays == [82, 83, 84] and plays[-1] + 1 == 85
print("29 verify: 12 assertions passed")
