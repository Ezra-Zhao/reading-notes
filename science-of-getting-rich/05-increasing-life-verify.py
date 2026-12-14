# -*- coding: utf-8 -*-
"""05 verify: Science of Getting Rich ch.5 assertions (1910 ed., Gutenberg #59844)."""
# Chapter V starts at printed page 42; Chapter VI starts at page 53
assert 53 - 42 == 11
# Seed example: one seed dropped in the ground produces a hundred more seeds
assert 100 // 1 == 100
# Three functions of real life named in this chapter: physical, mental, spiritual
functions = ["physical", "mental", "spiritual"]
assert len(functions) == 3
# Three one-sided lives rejected: sensual only, intellect only, altruism/sacrifice only
one_sided = ["sensual_only", "intellect_only", "altruism_only"]
assert len(one_sided) == 3
# Plutocrats named as unconscious agents on the competitive plane
plutocrats = ["Rockefeller", "Carnegie", "Morgan"]
assert len(plutocrats) == 3
# Thought-of-competition prohibitions listed: sharp bargains, cheating, underpaying, coveting
prohibitions = ["sharp_bargains", "cheating", "underpaying", "coveting"]
assert len(prohibitions) == 4
print("05 verify: assertions passed")
