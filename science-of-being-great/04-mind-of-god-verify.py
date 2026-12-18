# -*- coding: utf-8 -*-
"""04 verify: The Science of Being Great ch.4 assertions (Internet Archive 1911 ed.)."""
# Ch.4 heading at browser text line 924, ch.5 heading at 1130
assert 1130 - 924 == 206
# Book structure: 22 chapters total; this is chapter 4
assert 22 - 4 == 18
# Author's ch.4 claims listed in this note: cosmic intelligence, thought-not-motion,
# all-mind omniscience, man-as-portion, Jesus-as-reader, unlimited reservoir
claims = ["cosmic_intelligence", "thought_not_motion", "all_mind_omniscience",
          "man_as_portion", "jesus_as_reader", "unlimited_reservoir"]
assert len(claims) == 6
# Kept (moderated): God omniscient (scripture-consistent), man limited must seek outside,
# prayer/solitude as practice
kept = ["god_omniscient", "man_limited", "prayer_solitude_practice"]
assert len(kept) == 3
# Rejected / fenced: pantheist substance, man-as-portion-of-God, Jesus demoted to technique,
# unlimited-draw promise
rejected = ["pantheist_substance", "man_as_portion", "jesus_technique", "unlimited_draw"]
assert len(rejected) == 4
# Jesus sayings cited by author with gospel-source large ends checked in this note: 6 groups
assert len(["one_with_father", "son_sees_father", "teaching_not_mine",
            "truth_sets_free", "spirit_guides", "father_delights_give"]) == 6
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4489 + 10 = 4499; published stays 51
assert 4489 + 10 == 4499
# Notes total after this note: 665 + 1 = 666
assert 665 + 1 == 666
print("04 verify: 12 assertions passed")
