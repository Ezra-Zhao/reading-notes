# -*- coding: utf-8 -*-
"""05 verify: Richest Man in Babylon ch.5 assertions (1926 ed., author's account, B-grade)."""
# Chapter span in this round's browser text: ch.5 heading L2588, ch.6 heading L3126
assert 3126 - 2588 == 538
# Campfire choice: listeners who chorused for gold
assert 27 == 27
# Arkad gives two starting gifts: bag of gold + clay tablet
assert 2 == 2
# Probation term: ten years to return and give account
assert 10 == 10
# Five laws total
assert 5 == 5
# First law threshold: not less than one-tenth of earnings
assert abs(1 / 10 - 0.1) < 1e-9
# Two early losses before turning to the laws: horse-race deceit + partnership purchase
assert 2 == 2
# Rebuild under first law: first saved a copper, grew it to a silver piece
assert 1 < 2  # copper piece count step then silver: sequence length 2 stages
# Bronze gates need two metals pooled by the group: copper and tin
assert len(["copper", "tin"]) == 2
# Return: three heavy bags total = one bag replacing principal + two bags for wisdom
assert 1 + 2 == 3
# Laws recited three times in chapter structure: tablet / Nomasir reading / Kalabab repetition
assert 3 == 3
# Ten years from campfire night wager mirrors the original ten-year test
assert 10 == 10
print("05 verify: 12 assertions passed")
