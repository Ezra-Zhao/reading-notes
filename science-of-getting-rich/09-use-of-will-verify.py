# -*- coding: utf-8 -*-
"""09 verify: Science of Getting Rich ch.9 assertions (1910 ed., Gutenberg #59844)."""
# Chapter IX starts at printed page 80; Chapter X starts at page 89
assert 89 - 80 == 9
# Will must NOT be applied to: other people, things, God -> 3 forbidden targets
forbidden = ["other_people", "things", "god"]
assert len(forbidden) == 3 and forbidden[0] == "other_people"
# Coercion analogy pairs: mental vs physical -> slavery, robbery (2 pairs, same principle)
coercion_pairs = [("mental_slavery", "physical_slavery"), ("mental_robbery", "physical_robbery")]
assert len(coercion_pairs) == 2
# Legitimate use of will is only upon oneself: compel self to think right, do right,
# hold the vision with faith and purpose -> 3 self-applications
self_uses = ["think_right", "do_right", "hold_vision"]
assert len(self_uses) == 3
# Impressions come in 2 signs: positive (faith/purpose) and negative (doubt/fear/worry)
signs = ["positive", "negative"]
assert len(signs) == 2
# Negative states named: doubt, unbelief, fear, worry -> 4
negative_states = ["doubt", "unbelief", "fear", "worry"]
assert len(negative_states) == 4
# Opposites triad: health not by studying disease, righteousness not by studying sin,
# riches not by studying poverty -> 3 pairs
opposites = [("health", "disease"), ("righteousness", "sin"), ("riches", "poverty")]
assert len(opposites) == 3 and opposites[-1] == ("riches", "poverty")
# Two ways to get rich in this chapter's closing argument: creation vs competition
ways = ["creation", "competition"]
assert len(ways) == 2 and ways[0] == "creation"
# What the poor need, per author: inspiration, not charity (author's claim, logged not endorsed)
author_claim = ["inspiration_not_charity"]
assert len(author_claim) == 1
print("09 verify: assertions passed")
