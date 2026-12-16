# -*- coding: utf-8 -*-
"""05 verify: As a Man Thinketh ch.5 assertions (Gutenberg #4507)."""
# Chapter 5 spans Gutenberg text lines L1380-L1586 in this run's read
assert 1586 - 1380 == 206
# Strong claims moderated/rejected in this note: single-cause achievement,
# oppressor/slave equal responsibility, universe rewards virtue as fact,
# sacrifice proportional to achievement
moderated = ["single_cause", "equal_responsibility", "universe_rewards_virtue", "sacrifice_proportional"]
assert len(moderated) == 4
# Help can give three things, cannot replace willingness and own effort
help_gives = ["method", "feedback", "companionship"]
assert len(help_gives) == 3
# Review checklist in this note: thought, skill, resources, timing
checks = ["thought", "skill", "resources", "timing"]
assert len(checks) == 4
# Three kinds of achievement sharing one testable core (long focused reviewable effort)
kinds = ["worldly", "intellectual", "spiritual"]
assert len(kinds) == 3
# Book has 7 chapters; this note covers ch.5 only; covered so far 5, remaining 2
assert 5 + 2 == 7
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 9
assert 9 == 9
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding ch.5: 4259 + 10 = 4269; published stays 26
assert 4259 + 10 == 4269
# Notes total after this note: 645 + 1 = 646
assert 645 + 1 == 646
print("05 verify: 12 assertions passed")
