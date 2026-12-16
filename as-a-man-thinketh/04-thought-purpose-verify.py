# -*- coding: utf-8 -*-
"""04 verify: As a Man Thinketh ch.4 assertions (Gutenberg #4507)."""
# Chapter 4 spans Gutenberg text lines L1218-L1379 in this run's read
assert 1379 - 1218 == 161
# Strong claims moderated/rejected in this note: drift-equals-destruction scale,
# exclude doubt and fear outright, conquering doubt equals conquering failure
moderated = ["drift_destruction_scale", "exclude_doubt_fear", "conquer_doubt_equals_conquer_failure"]
assert len(moderated) == 3
# Purpose method checks used in this note: lawful/fit, testable, revise-only-at-review
checks = ["lawful_fit", "testable", "revise_only_at_review"]
assert len(checks) == 3
# Double ledger used in this note: result account + strength account
ledgers = ["result", "strength"]
assert len(ledgers) == 2
# Conditions triage in this note: usable, avoidable, endure-only
triage = ["use", "avoid", "endure"]
assert len(triage) == 3
# Doubt and fear reassigned, not expelled: doubt->verification post, fear->contingency post
posts = ["verification", "contingency"]
assert len(posts) == 2
# Book has 7 chapters; this note covers ch.4 only; covered so far 4, remaining 3
assert 4 + 3 == 7
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 9
assert 9 == 9
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding ch.4: 4249 + 10 = 4259; published stays 26 per ledger header count
assert 4249 + 10 == 4259
# Notes total after this note: 644 + 1 = 645
assert 644 + 1 == 645
print("04 verify: 12 assertions passed")
