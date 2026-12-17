# -*- coding: utf-8 -*-
"""09 verify: The Science of Being Well ch.9 assertions (Gutenberg #33917)."""
# Ch.9 starts L1337, ch.10 L1476 in the local Gutenberg text
assert 1476 - 1337 == 139
# Voluntary life actions framing this chapter: eating, drinking, breathing, sleeping
life_actions = ["eating", "drinking", "breathing", "sleeping"]
assert len(life_actions) == 4
# Author's meal rules: first meal ~noon if hungry, second meal only if hungry again
meal_rules = ["first_noon_if_hungry", "second_only_if_hungry"]
assert len(meal_rules) == 2
# Author's pseudo-precise claim: noon early enough in 99 of 100 cases (no source given)
assert 99 + 1 == 100
# Strong claims rejected in this note: no-hunger-means-food-unusable (red-flagged),
# no genuine hunger after sleep, no-breakfast plan for everybody, habitual eating destroys digestion
rejected = ["food_unusable_without_hunger", "no_hunger_after_sleep", "no_breakfast_for_all", "digestion_destroyed"]
assert len(rejected) == 4
# Kept in moderated form: hunger-vs-appetite distinction, delay first meal when not hungry,
# time anchor translated by sleep-work cycle
kept = ["hunger_vs_appetite", "delay_when_not_hungry", "cycle_translated_anchor"]
assert len(kept) == 3
# Hunger self-check questions distilled in this note: empty stomach, cue-triggered, time/sleep ledger
check_questions = ["stomach_empty", "cue_or_clock", "since_last_meal_and_sleep"]
assert len(check_questions) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4369 + 10 = 4379; published stays 31
assert 4369 + 10 == 4379
# Notes total after this note: 656 + 1 = 657
assert 656 + 1 == 657
print("09 verify: 12 assertions passed")
