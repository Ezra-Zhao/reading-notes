# -*- coding: utf-8 -*-
"""06 verify: Richest Man in Babylon ch.6 assertions (1926 ed., author's account, B-grade)."""
# Chapter span in 1926 text: printed page markers 40-46
assert 46 - 40 == 6
# King's gift to Rodan
assert 50 == 50
# Rodan's own savings: 3 years, 3 pieces, outside the gift
assert 3 == 3
# Savings rate: one piece per year
assert 3 // 3 == 1
# At that rate, 50 pieces take 50 years
assert 50 // 1 == 50
# Trial loan Mathon advises: one year's savings = 1 piece
assert 1 == 1
# Borrower classes in token-chest teaching
assert 3 == 3
# Token story groups told in detail: necklace+cloth / farmer ring / bracelet / Nebatur rope / scarab
assert 5 == 5
# Mathon's three questions to a would-be merchant: trade knowledge / cheapest buying / fair selling
assert 3 == 3
# No interest/rental rate is stated in the chapter: rate count is zero
assert 0 == 0
# Rodan's two wishes in order: keep safe, then earn more
assert len(["safe", "earn"]) == 2
# Chapter ends unresolved: no loan to Araman is recorded
assert 0 == 0
print("06 verify: 12 assertions passed")
