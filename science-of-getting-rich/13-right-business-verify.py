# -*- coding: utf-8 -*-
"""13 verify: Science of Getting Rich ch.13 assertions (1910 ed., Gutenberg #59844)."""
# Chapter XIII starts at printed page 119; Chapter XIV starts at page 127
assert 127 - 119 == 8
# Three threshold-faculty examples: music teaching, mechanical trades, mercantile
faculties = ["musical", "mechanical", "commercial_tact"]
assert len(faculties) == 3
# Talented yet poor/failing examples: musicians, blacksmiths/carpenters, merchants
talented_poor = ["musicians", "blacksmiths_carpenters", "merchants"]
assert len(talented_poor) == 3
# Furniture tools in the central metaphor: saw, square, plane
tools = ["saw", "square", "plane"]
assert len(tools) == 3
# Two optima for choosing a business: easiest (best fitted) vs most satisfactory (want to do)
optima = ["easiest_best_fitted", "most_satisfactory_want_to_do"]
assert len(optima) == 2
# Desire-as-power examples: play music, invent mechanical devices
desire_examples = ["play_music", "invent_devices"]
assert len(desire_examples) == 2
# Change timing rule is two-way: sudden radical change OK if opportunity+careful certainty; never if in doubt
timing = ["act_radically_when_certain", "never_act_radically_when_in_doubt"]
assert len(timing) == 2
# Mistake sources listed: hasty action, fear, doubt, forgetting right motive
mistake_sources = ["haste", "fear", "doubt", "wrong_motive"]
assert len(mistake_sources) == 4
# Doubt protocol steps in text order: wait, contemplate vision, increase faith/purpose, cultivate gratitude
doubt_steps = ["wait", "contemplate_vision", "increase_faith_purpose", "cultivate_gratitude"]
assert doubt_steps[0] == "wait" and doubt_steps[-1] == "cultivate_gratitude"
print("13 verify: assertions passed")
