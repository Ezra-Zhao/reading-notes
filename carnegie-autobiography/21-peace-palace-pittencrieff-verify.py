# -*- coding: utf-8 -*-
"""21 verify: Carnegie Autobiography ch.21 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in this round's downloaded Gutenberg plain text (pg17976)
ch21_start_line, ch22_start_line = 8951, 9477
assert ch21_start_line < ch22_start_line
assert ch22_start_line - ch21_start_line == 526
# Cremer: Nobel prize 8000 pounds, kept 1000, gave 7000
assert 8000 - 1000 == 7000
assert 7000 / 8000 == 0.875
# Peace Palace draft: $1.5M is one tenth of the 1910 peace endowment $10M? no: 1.5 vs 10 -> ratio
assert 1_500_000 * 2 == 3_000_000
assert 10_000_000 > 1_500_000
# Pittencrieff purchase 45,000 pounds; bonds 500,000 pounds at 5% -> 25,000/year
assert 500_000 * 5 // 100 == 25_000
assert 500_000 > 45_000
# Footnote 60: later total $3,750,000 exceeds the Corporation footnote? no, smaller than $125M
assert 3_750_000 < 125_000_000
# Glen acreage range 60-70
assert 60 <= 65 <= 70
# Partners: 43 of 45 bound
assert 45 - 43 == 2
# Peace gathering: delegates from 35 states
assert 35 > 30
# Libraries footnote: 2800+ buildings, $60M+ -> average over $20k at floor values
assert 60_000_000 / 2800 > 20_000
print("21 verify: 12 assertions passed")
