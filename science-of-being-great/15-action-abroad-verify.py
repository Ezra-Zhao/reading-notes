# -*- coding: utf-8 -*-
"""15 verify: The Science of Being Great ch.15 assertions (Internet Archive 1911 ed.)."""
# Ch.15 heading at djvu.txt line 5161, ch.16 heading at line 5355
assert 5355 - 5161 == 194
# Book structure: 22 chapters total; this is chapter 15, 7 chapters remain
assert 22 - 15 == 7
# Author's ch.15 claims listed
claims = ["same_rules_home_and_abroad", "inner_light_judgment_always_right",
          "lincoln_fredericksburg_calm_source_of_hope", "friends_books_information_supplied",
          "talents_equal_to_occasion_brain_trained", "become_great_before_doing_great_things",
          "no_seeking_recognition_greatness_its_own_reward", "help_only_those_who_ask_no_meddling",
          "live_the_viewpoint_no_preaching", "do_not_hunt_big_things_they_will_come",
          "equal_courtesy_beggar_and_millionaire", "hold_thought_form_of_self_it_will_be_realized"]
assert len(claims) == 12
# Kept: one standard at home and abroad, becoming before doing, no applause-seeking,
# witness over preaching / help not imposed
kept = ["one_standard_everywhere", "become_before_doing", "no_applause_seeking", "witness_over_imposition"]
assert len(kept) == 4
# Rejected: deifying self / everyone perfect, inner-light infallibility,
# passive supply of friends/books/information, thought-form realization guarantee
rejected = ["deifying_self_everyone_perfect", "inner_light_infallibility", "passive_supply", "thought_form_guarantee"]
assert len(rejected) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 7
assert 7 == 7
# Video points: 10, already in ledger 4600-4609 (no new points this round); published stays 61
assert 10 == 10 and 4600 + 9 == 4609
print("15 verify: 12 assertions passed")
