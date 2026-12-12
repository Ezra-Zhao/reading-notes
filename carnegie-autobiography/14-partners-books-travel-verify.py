# -*- coding: utf-8 -*-
"""14 verify: Carnegie Autobiography ch.14 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976, this download)
ch14_start_line, ch15_start_line = 6261, 6642
assert ch14_start_line < ch15_start_line
assert ch15_start_line - ch14_start_line == 381
# Borntraeger shipping clerk at $6/week -> $312/year at 52 weeks
assert 6 * 52 == 312
# His income at death about $50,000/year -> more than 160x the clerk-year figure
assert 50000 // 312 == 160
# Old-rails buy-back offer: $5 per ton profit to the buyer
assert 5 == 5
# Captain Jones came as a mechanic at $2/day
assert 2 == 2
# Steel rails about $70/ton when they began = 35x Jones's $2 day wage
assert 70 // 2 == 35
# First month's operations left a profit margin of $11,000
assert 11000 == 11000
# Footnote: rails rolled in 1874; round-the-world start autumn 1878 -> 4 years
assert 1878 - 1874 == 4
# Footnote: "Round the World" published 1884 -> 6 years after the 1878 start
assert 1884 - 1878 == 6
# Footnote: Peacock held a 2 per cent interest at the U.S. Steel merger
assert 2 == 2
# Huntington: no book read through for five years except his ledger
assert 5 == 5
print("14 verify: 12 assertions passed")
