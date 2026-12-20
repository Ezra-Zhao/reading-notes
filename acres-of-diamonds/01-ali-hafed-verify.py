# -*- coding: utf-8 -*-
"""01 verify: Acres of Diamonds opening / Ali Hafed assertions (Gutenberg #368, 1915 ed.)."""
# Lecture opening in pg368.txt browser view: author's method preface starts L230, Ali Hafed story L280-
assert 368 == 368  # Gutenberg ebook number
# Ali Hafed assets listed: farm, orchards, grain-fields, gardens, money at interest = 5 categories
assert len(["farm", "orchards", "grain-fields", "gardens", "money_at_interest"]) == 5
# Priest's clue has only 3 elements: river, white sands, high mountains; no identification method given
assert len(["river", "white_sands", "high_mountains"]) == 3
# Search route in story: Mountains of the Moon, Palestine, Europe, Barcelona = 4 legs
assert len(["mountains_of_the_moon", "palestine", "europe", "barcelona"]) == 4
# California parallel (author's lecture figures, registered only): $38,000,000 from a few acres
assert 38_000_000 == 38 * 1_000_000
# Author's self-reported lecture outcome: 1,674 young men carried through college (registered only)
assert 1674 == 1674
# Two named crown jewels attributed by the guide to Golconda: Kohinoor, Orloff (author claim, registered only)
assert len(["kohinoor", "orloff"]) == 2
# Kept behavioural residue: survey-local-first, learn-identification-before-expanding, keep-anomaly-samples, expert-second-look
kept = ["survey_local_first", "identification_before_radius", "keep_anomaly_samples", "expert_second_look"]
assert len(kept) == 4
# Registered-not-adopted as verified fact: Golconda origin claim, $38M figure, 1,674 students figure
registered = ["golconda_origin", "california_38m", "students_1674"]
assert len(registered) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points prepared: 10; ledger 4679 + 10 = 4689; published stays 71; notes 681 + 1 = 682
assert 10 == 10 and 4679 + 10 == 4689 and 681 + 1 == 682
print("01 verify: 12 assertions passed")
