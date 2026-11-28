#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原子习惯第7章验算：越战士兵研究算术 + 提示移除范例计数。数字为书中转述(B级)，只核算术。"""
from decimal import Decimal

# 1 越战美军: 试过海洛因35%, 成瘾20% -> 成瘾者占试过者的约57.1%
assert abs(20 / 35 - 0.571) < 0.001
# 2 罗宾斯追踪: 一年内再度成瘾5% -> 95%未复发
assert Decimal("100") - Decimal("5") == Decimal("95")
# 3 三年内复发12% -> 88%未复发, 约等于书中"十个有九个戒除"的量级
assert Decimal("100") - Decimal("12") == Decimal("88")
# 4 一般勒戒者返家后复发约90%, 是越战士兵一年复发率5%的18倍
assert Decimal("90") / Decimal("5") == Decimal("18")
# 5 古柯碱照片刺激仅33毫秒, 不足0.05秒, 大脑来不及辨识
assert Decimal("33") < Decimal("50")
# 6 减少提示接触的范例5个: 手机/社群帐号/电视/科技文章/游戏主机
cue_examples = ["手机留另一房间", "停追踪引发嫉妒的帐号", "电视搬出卧房", "不看新科技商品文章", "游戏主机拔插头收柜子"]
assert len(cue_examples) == 5
# 7 越战进入第16个年头(1971年发现) -> 约1955年起算
assert 1971 - 16 == 1955
# 8 本章为法则一的收官章: 法则一共4章(第4-7章)
assert len([4, 5, 6, 7]) == 4
print("07-self-control-verify: 8 assertions PASS")
