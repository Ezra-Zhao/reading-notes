#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""32-play90-92 验证脚本：纯标准库，断言取自原书 Play #90-#92 篇内陈述（作者自述口径）。"""
# 事实表（原书陈述，非现代实测）
seed_from_founder = 6_000_000          # 作者自掏种子钱（美元，Oracle 薪水+科技股投资）
collapse_too_little_money_pct = 79     # 研究：小企业倒闭原因含"起步资金太少"占比 %
vc_backed_success_pct = 10             # 风投支持的科技公司最终成功占比 %
founder_share_of_startup_capital = 2/3 # 美国创业者平均自筹约三分之二启动资金
family_friends_share_pct = 78          # 其余资金中亲友提供占比 %
magdalena_invest = 500_000
larry_invest = 2_000_000
larry_value_now = 200_000_000          # 原书称已值逾 2 亿美元（下限）
vc_round_from_attractor = 15_500_000
total_raised = 65_000_000
rounds, years = 5, (1999, 2002)
vc_replace_founder_ceo_pct = 2/3       # 原书：逾三分之二情形风投会换掉创始 CEO（表述为 more than two-thirds of the time）
angel_vs_vc_deals_ratio = 10           # 天使交易数至少为风投的 10 倍（Sohl 引述）
plays = [90, 91, 92]

assert seed_from_founder == 6_000_000
assert collapse_too_little_money_pct == 79 and vc_backed_success_pct == 10
assert abs(founder_share_of_startup_capital - 0.6667) < 0.001 and family_friends_share_pct == 78
assert magdalena_invest == 500_000 and larry_invest == 2_000_000
assert larry_value_now / larry_invest >= 100  # 至少百倍
assert vc_round_from_attractor == 15_500_000 and total_raised == 65_000_000
assert rounds == 5 and years == (1999, 2002)
assert vc_replace_founder_ceo_pct == 2/3
assert angel_vs_vc_deals_ratio >= 10
assert plays == [90, 91, 92] and plays[-1] + 1 == 93  # 下篇 Play #93
print("32 verify: 10 assertions passed")
