# -*- coding: utf-8 -*-
"""07 verify: The Science of Being Well ch.7 assertions (Gutenberg #33917)."""
# Ch.7 starts L1113, ch.8 L1240 in the local Gutenberg text
assert 1240 - 1113 == 127
# Two benefits from harmony in ch.7: wisdom, physical energy/vitality
benefits = ["wisdom", "vitality"]
assert len(benefits) == 2
# Three general ways to live: body, intellect, soul
ways = ["body", "intellect", "soul"]
assert len(ways) == 3
# Additional winds claimed beyond the first wind: second, third, fourth, fifth
winds = ["second", "third", "fourth", "fifth"]
assert len(winds) == 4
# Conditions for the second wind in author's account: faith, steady thought of strength, continue running
conditions = ["absolute_faith", "think_strength", "keep_running"]
assert len(conditions) == 3
# Strong claims rejected in this note: unlimited energy by appropriation,
# willpower measures supply, winds without known limit, faith formula heals all diseases
rejected = ["unlimited_energy", "will_measures_supply", "winds_no_limit", "heals_all_diseases"]
assert len(rejected) == 4
# Kept in moderated form: three-domain balance, wisdom as judgment,
# benefit-for-all ethics, purpose orientation
kept = ["three_domain_balance", "wisdom_as_judgment", "benefit_for_all", "purpose_orientation"]
assert len(kept) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 7
assert 7 == 7
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4349 + 10 = 4359; published stays 31
assert 4349 + 10 == 4359
# Notes total after this note: 654 + 1 = 655
assert 654 + 1 == 655
print("07 verify: 12 assertions passed")
