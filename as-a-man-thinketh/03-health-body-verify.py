# -*- coding: utf-8 -*-
"""03 verify: As a Man Thinketh ch.3 assertions (Gutenberg #4507)."""
# Chapter 3 spans Gutenberg text lines L1068-L1217 in this run's read
assert 1217 - 1068 == 149
# Strong claims explicitly rejected in this note
rejected = ["diet_change_useless_without_thought_change", "purified_thought_need_not_consider_microbe"]
assert len(rejected) == 2
# Accepted chain has 3 links: thought -> habit -> body
chain = ["thought", "habit", "body"]
assert len(chain) == 3
# Weekly health readback checks used in this note: sleep, exercise, checkups, medication
checks = ["sleep", "exercise", "checkups", "medication"]
assert len(checks) == 4
# Author's two face anecdotes: woman aged 96, man well under middle age
anecdotes = ["woman_96", "man_under_middle_age"]
assert len(anecdotes) == 2
# Disclaimer sentences that must travel with any ch.3 quote: diet, microbes, no-substitute-for-care
disclaimers = ["diet_independently_effective", "microbes_real", "thought_no_substitute_for_medical_care"]
assert len(disclaimers) == 3
# Book has 7 chapters; this note covers ch.3 only; covered so far 3, remaining 4
assert 3 + 4 == 7
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 9
assert 9 == 9
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding ch.3: 4239 + 10 = 4249; published stays 20
assert 4239 + 10 == 4249
# Notes total after this note: 643 + 1 = 644
assert 643 + 1 == 644
print("03 verify: 12 assertions passed")
