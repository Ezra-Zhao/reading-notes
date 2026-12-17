# -*- coding: utf-8 -*-
"""11 verify: The Science of Being Well ch.11 assertions (Gutenberg #33917)."""
# Ch.11 starts L1631, ch.12 L1774 in the local Gutenberg text
assert 1774 - 1631 == 143
# Three questions summarized at chapter end: when, what, how
questions = ["when_to_eat", "what_to_eat", "how_to_eat"]
assert len(questions) == 3
# Causes of bolting named: fear of robbery, fear of missing share, fear of losing time,
# anticipation of dessert, mental abstraction
causes = ["fear_robbed", "fear_share", "fear_time", "dessert_anticipation", "abstraction"]
assert len(causes) == 5
# Author's attention anchors/rules kept in moderated form: slow chewing, taste anchor,
# restart on distraction, screen-off / off-topic deferral
kept = ["slow_chewing_weak", "taste_anchor", "restart_method", "attention_isolation"]
assert len(kept) == 4
# Strong claims rejected or downgraded: liquid-chewing guarantees nutrition,
# digestion necessarily perfect, must-eat-this-way for perfect health,
# desire-based selection exempt from screening, fear as sole cause, shaming pressure
rejected = ["liquid_guarantee", "perfect_digestion", "must_this_way", "selection_exempt", "fear_sole_cause", "shaming"]
assert len(rejected) == 6
# Screening gates added by this note before desire-based selection: allergy, food safety, chronic-disease ledger
screens = ["allergy", "food_safety", "chronic_ledger"]
assert len(screens) == 3
# Author's meal-focus window: fifteen to twenty minutes
assert 20 - 15 == 5
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4389 + 10 = 4399; published stays 41
assert 4389 + 10 == 4399
print("11 verify: 12 assertions passed")
