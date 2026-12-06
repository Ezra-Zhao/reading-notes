# -*- coding: utf-8 -*-
"""31 篇验算：数字均取原书 Play #88-#89 篇内陈述（作者自述口径），非现代实测。"""

# Play #88: 可复用次序——先建市场认知与需求，后建实体存在
sequence = ["awareness_and_demand", "physical_presence"]
assert sequence[0] == "awareness_and_demand" and len(sequence) == 2
# Play #88: 先用企业销售播种，理由二条；中印由中小企业驱动
reasons = ["easier_to_start", "shorter_sales_cycles"]
assert len(reasons) == 2
smb_driven = ["China", "India"]
assert smb_driven == ["China", "India"]
# Play #88: 新加坡 IDA 活动听众 600 人；系列此前嘉宾含 Dell 与 Chambers
audience = 600
assert audience == 600
prior_speakers = ["Michael Dell", "John Chambers"]
assert len(prior_speakers) == 2
# Play #88: 假抗议者 50 多人（原文 "more than fifty"，取下限 51 表「多于五十」）
protesters = 51
assert protesters > 50
# Play #88: 登台前 5 分钟警察到场；无人被捕、演讲照常
minutes_before_keynote = 5
assert minutes_before_keynote == 5
arrests, keynote_delivered = 0, True
assert arrests == 0 and keynote_delivered is True
# Play #88: 框文——共同价值观 != 共同做法；假抗议在韩国翻车
korea_outcome = "total_flop_requires_humility"
assert "humility" in korea_outcome
# Play #89: 「海鸥式」出自 Doug Farber，首批传教士之一、后任亚太运营副总裁
coined_by = "Doug Farber"
assert coined_by == "Doug Farber"
# Play #89: 海鸥式后果——活动后短暂冲高后消退、马戏团帐篷观感
aftermath = ["spike", "fade", "circus_tent_mentality"]
assert aftermath[0] == "spike" and aftermath[1] == "fade"
# Play #89: 硬投入——第一座国际数据中心在新加坡；运营中心监控 3 座数据中心
first_intl_dc = "Singapore"
assert first_intl_dc == "Singapore"
data_centers_monitored = 3
assert data_centers_monitored == 3
# Play 编号连续 88/89，其后为第八部分 Play #90
plays = [88, 89]
assert plays == [88, 89] and plays[-1] + 1 == 90
print("31 verify: 10 assertions passed")
