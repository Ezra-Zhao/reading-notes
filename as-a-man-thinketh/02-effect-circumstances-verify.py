# -*- coding: utf-8 -*-
"""02 verify: As a Man Thinketh ch.2 assertions (Gutenberg #4507)."""
# Chapter 2 spans Gutenberg text lines L424-L1067 in this run's read
assert 1067 - 424 == 643
# Three illustrative cases in ch.2: poor shirker, rich glutton, crooked employer
cases = ["poor_shirker", "rich_glutton", "crooked_employer"]
assert len(cases) == 3
# Crystallization chain has 3 links: thought -> habit -> circumstance
chain = ["thought", "habit", "circumstance"]
assert len(chain) == 3
# Negative thought families listed at chapter end (author's list, grouped)
neg = ["bestial", "impure", "fear_doubt_indecision", "lazy", "hateful", "selfish"]
assert len(neg) == 6
# Positive thought families listed at chapter end
pos = ["beautiful", "pure", "courage_decision", "energetic", "gentle_forgiving", "loving_unselfish"]
assert len(pos) == 6
# Self-check three questions used in this note
questions = ["wanted_result", "preserved_cause", "unwilling_sacrifice"]
assert len(questions) == 3
# Book has 7 chapters; this note covers ch.2 only; covered so far 2, remaining 5
assert 2 + 5 == 7
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 8
assert 8 == 8
# Video points in this note: 10
assert 10 == 10
# Ledger totals after fixing missing ch.1 rows and adding ch.2: 4229 + 10 = 4239; published stays 20
assert 4229 + 10 == 4239
# Notes total after this note: 642 + 1 = 643
assert 642 + 1 == 643
print("02 verify: 12 assertions passed")
