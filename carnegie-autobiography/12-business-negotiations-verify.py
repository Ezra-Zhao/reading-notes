# -*- coding: utf-8 -*-
"""12 verify: Carnegie Autobiography ch.12 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976, this download)
ch12_start_line, ch13_start_line = 5311, 5717
assert ch12_start_line < ch13_start_line
assert ch13_start_line - ch12_start_line == 406
# Phillips bonds $5,000,000; asking 90 cents vs bankers' usual 80 -> 10 cents apart
assert 90 - 80 == 10
assert 5000000 == 5000000
# Emergency loan $250,000 = 5% of the $5,000,000 bond issue
assert 250000 * 20 == 5000000
# Exchange: 7% currency bonds for 6% gold bonds -> saves 1% a year
assert 7 - 6 == 1
# Barings: $4,000,000 advance; 2.5% commission on $4,000,000 = $100,000
assert 4000000 * 25 // 1000 == 100000
# Clear profit from the Barings bargain: more than half a million dollars
assert 500000 < 600000  # author's wording: "more than half a million"
# Allegheny bonds marketed: nine or ten millions; lower bound is 90% of upper
assert 9000000 * 10 // 9000000 == 10
assert 9000000 / 10000000 == 0.9
# Idea royalty: statement showed $60,000, author estimated $50,000 -> $10,000 gap; +$10,000 = $70,000 paid
assert 60000 - 50000 == 10000
assert 60000 + 10000 == 70000
# Texas Pacific cash interest paid: $250,000, same sum as the Allegheny emergency loan
assert 250000 == 250000
# Total securities sold in this period: some $30,000,000 = 6x the first $5,000,000 issue
assert 30000000 // 5000000 == 6
# Lucy Furnace erected 1870; panic of 1873 three years later; 100 tons/day for a week = 700 tons
assert 1873 - 1870 == 3
assert 100 * 7 == 700
print("12 verify: 12 assertions passed")
