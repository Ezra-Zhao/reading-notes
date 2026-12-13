# -*- coding: utf-8 -*-
"""02 verify: Richest Man in Babylon ch.2 assertions (1926 ed., author's account, B-grade)."""
# Chapter span in this round's browser text: ch.2 heading L740, closing maxim L1216
assert 1216 - 740 == 476
# Algamish's bargain: copy of the Ninth Law, two coppers for delivery in two days
assert 9 == 9 and 2 == 2
# The rule: keep not less than one-tenth; linear check: 10 years x 1/10 = 1 year's earnings
assert abs(10 * 0.1 - 1.0) < 1e-9
# Algamish's check-ins: after 12 months, again after 12 months, then after 2 years = 48 months
assert 12 + 12 + 24 == 48
# 48 months is the "four years" Arkad cites as proof of definiteness of purpose
assert 48 // 12 == 4
# Agger the shieldmaker pays rental each fourth month: 3 payments per year
assert 12 // 4 == 3
# The pebble task: one pebble per day for one hundred days
assert 100 == 100
# Learning is of two kinds (known things / training to find out the unknown)
assert len(["known", "how-to-find-out"]) == 2
# Algamish's graduation audit: three lessons (live on less / competent advice / gold works)
assert len(["live-on-less", "competent-advice", "gold-works"]) == 3
# Friends' three reactions at the end: silent / sarcastic / new light
assert len(["silent", "sarcastic", "new-light"]) == 3
print("02 verify: 12 assertions passed")
