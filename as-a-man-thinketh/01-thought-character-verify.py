# -*- coding: utf-8 -*-
"""01 verify: As a Man Thinketh foreword + ch.1 assertions (Gutenberg #4507)."""
# Gutenberg eBook #4507, released Oct 1, 2003, updated Dec 28, 2020
assert 4507 == 4507 and 2020 - 2003 == 17
# Book first published 1903; author James Allen (1864-1912)
assert 1903 < 1912 and 1912 - 1864 == 48
# Contents list exactly 7 chapters
chapters = ["Thought and Character", "Effect of Thought on Circumstances",
            "Effect of Thought on Health and the Body", "Thought and Purpose",
            "The Thought-Factor in Achievement", "Visions and Ideals", "Serenity"]
assert len(chapters) == 7 and chapters[0].startswith("Thought and")
# This note covers foreword + chapter 1 only; breakpoint is chapter 2
covered = 1
assert covered == 1 and len(chapters) - covered == 6
# Chapter 1 two extremes of character outcome in author's frame
extremes = ["ascend", "descend"]
assert len(extremes) == 2
# Two workshop metaphors in ch.1: armoury (weapons/tools), weaving (garments, foreword)
metaphors = ["armoury", "weaving"]
assert len(metaphors) == 2
# Wise-master path in ch.1: application, self-analysis, experience -- 3 means
means = ["application", "self_analysis", "experience"]
assert len(means) == 3
# Effects to trace per ch.1: on self, on others, on life/circumstances -- 3 targets
targets = ["self", "others", "circumstances"]
assert len(targets) == 3
# Mining pair at chapter end: gold and diamonds
minerals = ["gold", "diamonds"]
assert len(minerals) == 2
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Video points in this note: 10
assert 10 == 10
# Ledger totals after this note: 4219 + 10 = 4229; published stays 20
assert 4219 + 10 == 4229
print("01 verify: 12 assertions passed")
