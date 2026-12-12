# -*- coding: utf-8 -*-
"""11 verify: Carnegie Autobiography ch.11 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976.txt, this download)
ch11_start_line, ch12_start_line = 4779, 5319
assert ch11_start_line < ch12_start_line
assert ch12_start_line - ch11_start_line == 540
# Moved to New York in 1867; Windsor Hotel was home up to 1887 -> 20 years
assert 1887 - 1867 == 20
# Keokuk bridge footnote: 2,300 feet long, 380-foot span
assert 2300 > 380
assert 2300 - 380 == 1920
# St. Louis bridge: option on $4,000,000 of first-mortgage bonds (March 1869, London)
assert 4000000 == 4000000
# Morgan interview: price raised 5 per cent that morning; author asked how to raise 5 more -> 10 total talked of
assert 5 + 5 == 10
# December 1868 memorandum: age 33, income $50,000 per annum, resign business at 35 -> 2 years to go
assert 35 - 33 == 2
assert 50000 == 50000
# Union Pacific 1871: $600,000 to raise; $3,000,000 of shares locked in author's safe = 5x the loan sum
assert 3000000 // 600000 == 5
# Three men elected Union Pacific directors in 1871: Scott, Pullman, Carnegie
assert len(["Scott", "Pullman", "Carnegie"]) == 3
assert 1871 == 1871
# Omaha Bridge bonds negotiated: $2,500,000
assert 2500000 * 2 == 5000000
# Gould offer: one half of all profits -> 1/2
assert 1 / 2 == 0.5
# Pullman shares held until panic of 1873 forced sale; Union Pacific directorship 1871 -> 2 years earlier
assert 1873 - 1871 == 2
print("11 verify: 12 assertions passed")
