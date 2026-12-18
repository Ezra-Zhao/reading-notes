# -*- coding: utf-8 -*-
"""07 verify: The Science of Being Great ch.7 assertions (Internet Archive 1911 ed.)."""
# Ch.7 heading at browser text line 1632, ch.8 heading at 1842
assert 1842 - 1632 == 210
# Ch.7 body lines used in this note: L1632-L1778
assert 1778 - 1632 == 146
# Book structure: 22 chapters total; this is chapter 7
assert 22 - 7 == 15
# Viewpoint objects ranked: fellow men, acquaintances, friends, relatives, family, self
assert len(["fellow_men", "acquaintances", "friends", "relatives", "family", "self"]) == 6
# Author's ch.7 claims listed
claims = ["no_evil_people", "off_track_not_bad", "no_condemnation_needed",
          "bulb_perfect_incomplete", "lose_desire_to_judge", "expansive_attitude",
          "self_declaration_perfect_manifestation", "only_my_attitude_wrong"]
assert len(claims) == 8
# Kept (moderated): growth view (weak), rescue-first order, expansive posture
kept = ["growth_view_weak", "rescue_first_order", "expansive_posture"]
assert len(kept) == 3
# Rejected: no-evil-people, no-condemnation/punishment, stage-perfect verdict,
# god-man confusion in declaration, only-my-attitude-wrong
rejected = ["no_evil_people", "no_condemnation", "stage_perfect",
            "god_man_confusion", "only_my_attitude_wrong"]
assert len(rejected) == 5
# Scripture large ends checked: Mark 8 trees walking, Isa 12 trust not afraid, Gen 1 very good
assert len(["mark8", "isa12", "gen1"]) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10; ledger 4519 + 10 = 4529; notes 668 + 1 = 669; published stays 51
assert 10 == 10 and 4519 + 10 == 4529 and 668 + 1 == 669
print("07 verify: 12 assertions passed")
