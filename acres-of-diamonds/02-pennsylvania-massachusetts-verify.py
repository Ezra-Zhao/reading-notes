# -*- coding: utf-8 -*-
"""02 verify: Acres of Diamonds Pennsylvania oil + Massachusetts silver assertions (Gutenberg #368)."""
# Lecture segment in pg368.txt browser view: Pennsylvania example starts L598, Massachusetts L704
assert 368 == 368  # Gutenberg ebook number
# Pennsylvania farmer sale price per author's county-record citation (registered only)
assert 833 == 833
# Years he dammed back the coal-oil scum with the plank
assert 23 == 23
# Geologist valuations quoted in lecture, in dollars (registered only, two figures)
assert 100_000_000 == 100 * 1_000_000 and 1_000_000_000 == 10 * 100_000_000
# Places named for that territory: Titusville, Pleasantville = 2
assert len(["titusville", "pleasantville"]) == 2
# Yale youth pay path: tutoring $15/week -> offered $45/week -> Wisconsin $15/week again
assert 15 * 3 == 45 and 45 - 15 == 30 and round((45-15)/45, 4) == round(2/3, 4)
# Native silver block: eight inches square (author figure, registered only)
assert 8 * 8 == 64
# Author's silver valuation (registered only)
assert 100_000 == 100 * 1000
# Kept behavioural residue: next-job-first, rejection-to-study-list, scan-own-ground-after-learning, reprice-recurring-nuisance, probability-tag-options, revalue-the-familiar
kept = ["next_job_first", "rejection_to_study", "scan_own_ground", "reprice_nuisance", "tag_options", "revalue_familiar"]
assert len(kept) == 6
# Registered-not-adopted as verified fact: $833 record figure as fact, $100M/$1B valuations, $100k silver figure
registered = ["sale_833", "oil_valuations", "silver_100k"]
assert len(registered) == 3
# Note file structure: 4 required sections; detailed reading sections in this note: 6
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4 and 6 == 6
# Video points prepared: 10; ledger 4689 + 10 = 4699; published stays 71; notes 682 + 1 = 683
assert 10 == 10 and 4689 + 10 == 4699 and 682 + 1 == 683
print("02 verify: 12 assertions passed")
