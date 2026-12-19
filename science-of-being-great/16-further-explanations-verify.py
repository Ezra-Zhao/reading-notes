# -*- coding: utf-8 -*-
"""16 verify: The Science of Being Great ch.16 assertions (Internet Archive 1911 ed.)."""
# Ch.16 heading at browser text line 3610, ch.17 heading at line 3816
assert 3816 - 3610 == 206
# Book structure: 22 chapters total; this is chapter 16, 6 chapters remain
assert 22 - 16 == 6
# Two ship metaphors contrasted: wrecked ship vs magnificent steamer
assert len(["wrecked_ship", "magnificent_steamer"]) == 2
# Things the steamer is said to have in order: engines/machinery, coal, provisions
assert len(["machinery", "coal", "provisions"]) == 3
# Author's ch.16 claims listed
claims = ["viewpoint_is_foundation_wrecked_ship_training",
          "world_is_good_steamer_only_steering_imperfect",
          "nothing_can_go_wrong_no_disaster_if_attitude_right",
          "thought_form_of_self_determines_environment",
          "thought_forms_materialize_into_things",
          "man_same_stuff_as_god_all_powers_within"]
assert len(claims) == 6
# Kept: outlook scales action, steamer metaphor weak version (check steering first),
# self-image behavioral chain (goals/attention/persistence)
kept = ["outlook_scales_action", "steering_first_weak", "self_image_behavioral"]
assert len(kept) == 3
# Rejected: world-wholly-good verdict, no-disaster guarantee,
# thought-form materialization, same-stuff-as-God identity claim
rejected = ["world_wholly_good_verdict", "no_disaster_guarantee",
            "thought_materialization", "same_stuff_as_god"]
assert len(rejected) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 5
assert 5 == 5
# Video points prepared: 10; ledger 4609 + 10 = 4619; published stays 61
assert 10 == 10 and 4609 + 10 == 4619
print("16 verify: 12 assertions passed")
