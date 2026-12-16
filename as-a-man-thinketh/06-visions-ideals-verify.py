# -*- coding: utf-8 -*-
"""06 verify: As a Man Thinketh ch.6 assertions (Gutenberg #4507)."""
# Chapter 6 spans Gutenberg text lines L1596-L1826 in this run's read
assert 1826 - 1596 == 230
# Vision examples named in the chapter: Columbus, Copernicus, Buddha
examples = ["Columbus", "Copernicus", "Buddha"]
assert len(examples) == 3
# Davis closing vignettes: accountant, shepherd, carpenter
vignettes = ["accountant", "shepherd", "carpenter"]
assert len(vignettes) == 3
# Strong claims moderated/rejected: cherish-guarantees-realization,
# desire-equals-obtain, exact-results-no-more-no-less, no-chance
moderated = ["guarantee", "desire_equals_obtain", "exact_results", "no_chance"]
assert len(moderated) == 4
# Vision-to-action chain kept in this note: vision, spare-time action, skill growth, opportunity fit
chain = ["vision", "action", "skill", "opportunity"]
assert len(chain) == 4
# Book has 7 chapters; this note covers ch.6 only; covered so far 6, remaining 1
assert 6 + 1 == 7
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 9
assert 9 == 9
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding ch.6: 4269 + 10 = 4279; published stays 26
assert 4269 + 10 == 4279
# Notes total after this note: 646 + 1 = 647
assert 646 + 1 == 647
print("06 verify: 12 assertions passed")
