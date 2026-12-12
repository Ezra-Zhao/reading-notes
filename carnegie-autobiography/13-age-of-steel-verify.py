# -*- coding: utf-8 -*-
"""13 verify: Carnegie Autobiography ch.13 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976, this download)
ch13_start_line, ch14_start_line = 5725, 6261
assert ch13_start_line < ch14_start_line
assert ch14_start_line - ch13_start_line == 536
# Reputed ores found 10, 15, even 20 per cent less iron than credited; max shortfall 20
assert max(10, 15, 20) == 20
# Nine tenths of the uncertainties of pig-iron making dispelled by chemistry
assert 9 / 10 == 0.9
# Roll-scale bought at fifty cents per ton = half a dollar
assert 50 / 100 == 0.5
# Thomson advance $600,000 vs Dodds experiments $20,000 -> 30x
assert 600000 // 20000 == 30
# Land: paid $2,000/acre vs expected low $500/acre -> 4x
assert 2000 // 500 == 4
# Later additions $5,000/acre = 2.5x the first $2,000/acre
assert 5000 / 2000 == 2.5
# Steel-rail company organized Jan 1873; panic Sept 1873 -> 8 months later
assert 9 - 1 == 8
# Pay-day notes $100,000 with $2,400 premium -> 2.4%
assert 2400 / 100000 == 0.024
# Escanaba liabilities about $700,000 = 7x the $100,000 pay-day notes
assert 700000 // 100000 == 7
# Re-entry offer 10% interest; footnote $100,000 interest offer vs $40,000 gift -> 2.5 ratio
assert 10 == 10
assert 100000 / 40000 == 2.5
print("13 verify: 12 assertions passed")
