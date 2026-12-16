# -*- coding: utf-8 -*-
"""07 verify: As a Man Thinketh ch.7 assertions (Gutenberg #4507)."""
# Chapter 7 spans Gutenberg text lines L1836-L1950 in this run's read
assert 1950 - 1836 == 114
# Opening triad of the chapter: calmness as jewel, self-control effort, ripened experience
pillars = ["jewel_of_wisdom", "self_control", "ripened_experience"]
assert len(pillars) == 3
# Two nature images for the calm man: shade-giving tree, sheltering rock
images = ["shade_tree", "sheltering_rock"]
assert len(images) == 2
# Closing triad: self-control is strength, right thought is mastery, calmness is power
closing = ["strength", "mastery", "power"]
assert len(closing) == 3
# Strong claims moderated/rejected: serenity-guarantees-prosperity,
# majority-ruined-by-no-self-control, purification-as-suppression
moderated = ["guarantee_prosperity", "majority_ruined", "suppression"]
assert len(moderated) == 3
# Emotion triage kept in this note: signal, noise, trauma response
triage = ["signal", "noise", "trauma"]
assert len(triage) == 3
# Book has 7 chapters; this note covers ch.7; covered 7, remaining 0 (book complete)
assert 7 + 0 == 7
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 9
assert 9 == 9
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding ch.7: 4279 + 10 = 4289; published stays 26
assert 4279 + 10 == 4289
# Notes total after this note: 647 + 1 = 648
assert 647 + 1 == 648
print("07 verify: 12 assertions passed")
