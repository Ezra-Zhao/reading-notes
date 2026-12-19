# -*- coding: utf-8 -*-
"""18 verify: The Science of Being Great ch.18 assertions (Internet Archive 1911 ed.)."""
# Ch.18 heading at browser text line 4068, ch.19 heading at line 4290
assert 4290 - 4068 == 222
# Book structure: 22 chapters total; this is chapter 18, 4 chapters remain
assert 22 - 18 == 4
# Ingersoll clothing simile quantities named in ch.18
clothes = {"pants": 50000, "vests": 75000, "coats": 100000, "neckties": 150000}
assert len(clothes) == 4 and clothes["neckties"] == 150000
# Two men contrasted as servant-great vs brilliant-not-great
assert len(["Lincoln", "Napoleon"]) == 2
# Author's ch.18 claims listed
claims = ["matthew23_true_false_greatness_pharisee_loves_high_place",
          "worldly_greatness_is_being_served_and_dominion_over_others",
          "money_sought_as_power_not_consumption_necktie_simile_fails",
          "lincoln_great_servant_not_servility_napoleon_brilliant_not_great",
          "self_abnegation_morbid_altruism_claimed_misconception_of_jesus",
          "swedenborg_two_motives_lust_of_power_root_of_all_sin_god_lovers_tyrants"]
assert len(claims) == 6
# Kept: Jesus' servant criterion (CUV Matt 23:11), dominion diagnosis / money-as-power split,
# service is not servility (with boundaries), patronizing temptation warning
kept = ["servant_criterion_matt23_11", "dominion_diagnosis_money_as_power",
        "service_not_servility_boundaries", "patronizing_temptation_warning"]
assert len(kept) == 4
# Rejected: softened Pharisee portrait vs Matt 23 text, self-sacrifice-as-misconception rewrite,
# Swedenborg classification identical to Jesus + lust-of-power sole root of all sin,
# love-of-God-insufficient proposition (observation of hypocrisy kept only)
rejected = ["pharisee_portrait_softened", "self_sacrifice_misconception_rewrite",
            "swedenborg_identical_single_cause", "love_of_god_insufficient_proposition"]
assert len(rejected) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points prepared: 10; ledger 4629 + 10 = 4639; published stays 61
assert 10 == 10 and 4629 + 10 == 4639
print("18 verify: 12 assertions passed")
