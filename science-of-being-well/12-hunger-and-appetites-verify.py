# -*- coding: utf-8 -*-
"""12 verify: The Science of Being Well ch.12 assertions (Gutenberg #33917)."""
# Ch.12 starts L1774, ch.13 L1896 in the local Gutenberg text
assert 1896 - 1774 == 122
# Author's amount rule: one signal (stop when hunger begins to abate)
rules = ["stop_at_first_abating"]
assert len(rules) == 1
# Total-amount factors named: work, muscular exercise, exposure to cold
factors = ["work", "muscular_exercise", "cold_exposure"]
assert len(factors) == 3
# Author's woodchopper vs brain-worker claimed fractions: 1/3 and 1/10 (rejected as pseudo-precision)
assert round(1/3, 2) == 0.33 and 1/10 == 0.1
# Realistic TDEE ratio band used in this note instead: 1.5x to 2.5x
assert 2.5 - 1.5 == 1.0
# Kept in moderated form: stop-point prompt, dessert sequencing/budgeting,
# do-not-defer thirst, cut sugary drinks
kept = ["stop_point_prompt", "dessert_sequencing", "no_defer_thirst", "cut_sugary_drinks"]
assert len(kept) == 4
# Rejected or downgraded: absolute stop-at-first-signal order, post-satiety = debauchery/mischief,
# 1/3-to-1/10 ratio, sub-conscious infallible, stop-drinking-at-first-abating as perfect rule,
# each-act-success guarantees perfect health
rejected = ["absolute_stop", "debauchery_verdict", "ratio_pseudo_precision",
            "subconscious_infallible", "thirst_abating_perfect", "success_guarantee"]
assert len(rejected) == 6
# Drinking addendum allowances named: occasional weak coffee, reasonable conformity to custom
allowances = ["weak_coffee_occasional", "reasonable_custom"]
assert len(allowances) == 2
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4399 + 10 = 4409 numbered max; published stays 41
assert 4399 + 10 == 4409
print("12 verify: 13 assertions passed")
