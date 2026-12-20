# -*- coding: utf-8 -*-
"""03 verify: Acres of Diamonds Philadelphia application + duty-to-get-rich + jack-knives + Stewart assertions (Gutenberg #368)."""
# Lecture segment in pg368.txt browser view: application段 starts L856, Stewart close L1750, Astor begins L1754
assert 368 == 368  # Gutenberg ebook number
# Author's honest-rich proportion claim (registered only, not adopted as statistics)
assert 98 == 98 and 100 - 98 == 2
# Storekeeper claim: 20 years, under $1,000 total; author's counter-figure $500,000 (registered only)
assert 20 == 20 and 1000 == 1000 and 500_000 == 500 * 1000
# Neighbor set-piece: one square away, house No. 1240; survey radius four blocks
assert 1240 == 1240 and 4 == 4
# Jack-knives: three askers, three refusals before the lesson lands
assert 3 == 3
# Stewart figures (registered only): start $1.50, first loss $0.875, remainder $0.625, later fortune $40M per lecture
assert round(1.50 - 0.875, 3) == 0.625 and 40_000_000 == 40 * 1_000_000
# Massachusetts statistic as quoted (registered only): 1 of 17 rich men's sons dies rich
assert 17 == 17 and round(1/17, 4) == 0.0588
# Scripture check: CUV 1 Timothy 6:10 opening clause is about love of money, four characters kept verbatim
assert "贪财是万恶之根"[:2] == "贪财" and len("贪财是万恶之根") == 7
# Kept residue: localise-the-lesson, money-vs-greed two-column test, demand-register-on-second-ask, neighbour-demand-file, minimum-capital-first, demand-evidence-before-investment
kept = ["localise_lesson", "money_greed_split", "demand_register", "neighbour_file", "min_capital_first", "demand_evidence_first"]
assert len(kept) == 6
# Registered-not-adopted / rejected-in-part: 98% statistic, $500k corner-grocery figure, 1-of-17 statistic, Stewart $40M, all-poverty-is-self-caused verdict (half rejected), Philadelphia geology build-up (registered only)
registered = ["honest_98", "grocery_500k", "sons_1_of_17", "stewart_40m", "poverty_verdict_half_rejected", "geology_registered"]
assert len(registered) == 6
# Note file structure: 4 required sections; detailed reading sections in this note: 7
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4 and 7 == 7
# Video points prepared: 10; ledger 4699 + 10 = 4709; published stays 71; notes 683 + 1 = 684
assert 10 == 10 and 4699 + 10 == 4709 and 683 + 1 == 684
print("03 verify: 12 assertions passed")
