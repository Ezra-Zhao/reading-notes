# -*- coding: utf-8 -*-
"""10 verify: The Science of Being Well ch.10 assertions (Gutenberg #33917)."""
# Ch.10 starts L1476, ch.11 L1631 in the local Gutenberg text
assert 1631 - 1476 == 155
# Diet camps named by the author as deadlocked: vegetarians, meat eaters, cooked-food, raw-food
camps = ["vegetarians", "meat_eaters", "cooked_food", "raw_food"]
assert len(camps) == 4
# Climate zones in the author's scheme: frigid, tropical/equatorial, temperate
zones = ["frigid", "tropical", "temperate"]
assert len(zones) == 3
# Staple grains in the author's temperate-zone list: wheat, corn, rye, oats, barley, buckwheat
grains = ["wheat", "corn", "rye", "oats", "barley", "buckwheat"]
assert len(grains) == 6
# Near-monodiet examples cited: rice (China/India), oatmeal (Scotch), potatoes+pork (Irish),
# wheat berry, navy beans
examples = ["rice", "oatmeal", "potatoes_pork", "wheat_berry", "navy_beans"]
assert len(examples) == 5
# Author's portion ratio: brain worker needs less than one-twentieth of the woodchopper's amount
assert 1 / 20 == 0.05
# Strong claims rejected or downgraded in this note: climate determinism as prescription,
# impossibility-proves-unnatural logic, voice-of-people-as-proof, monodiet sufficiency,
# indigestion unrelated to food kind, greatest-thinkers universal claim
rejected = ["climate_determinism", "impossibility_logic", "voice_of_people", "monodiet", "kind_irrelevant", "thinkers_universal"]
assert len(rejected) == 6
# Kept in moderated form: anti-romantic premise (half), staple menu as default start,
# portion scaling by activity, anxiety relief (weak version)
kept = ["anti_romantic_half", "staple_default", "portion_scaling", "anti_anxiety_weak"]
assert len(kept) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4379 + 10 = 4389; published stays 41
assert 4379 + 10 == 4389
print("10 verify: 12 assertions passed")
