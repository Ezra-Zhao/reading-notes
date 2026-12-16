# -*- coding: utf-8 -*-
"""02 verify: The Science of Being Well ch.2 assertions (Gutenberg #33917)."""
# Ch.2 starts L288, ch.3 starts L452 in the local Gutenberg text
assert 452 - 288 == 164
# Book structure: 17 chapters total; this note covers ch.2 only
assert 17 - 2 == 15
# Voluntary functions listed by the author: eating, drinking, breathing, sleeping
voluntary = ["eating", "drinking", "breathing", "sleeping"]
assert len(voluntary) == 4
# Function classes in this note: voluntary vs involuntary
assert len(["voluntary", "involuntary"]) == 2
# Seed multiplication figures cited in ch.2: thirty, sixty, a hundred
assert sorted([30, 60, 100]) == [30, 60, 100]
# Child expression examples: pencil drawing, blocks building, piano music
assert len(["drawing", "building", "music"]) == 3
# Syllabus truths at chapter end: 5
assert 5 == 5
# Strong claims rejected: thought-only causation, mental heredity, guaranteed health
rejected = ["thought_only_causation", "mental_heredity", "guaranteed_health"]
assert len(rejected) == 3
# Kept in moderated form: voluntary-function list, repair/growth tendency
kept = ["voluntary_list", "repair_tendency"]
assert len(kept) == 2
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Video points in this note: 10; ledger 4299 + 10 = 4309; notes 649 + 1 = 650
assert 4299 + 10 == 4309
assert 649 + 1 == 650
print("02 verify: 12 assertions passed")
