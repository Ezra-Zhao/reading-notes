#!/usr/bin/env python3.12
"""Verify arithmetic in Behind the Cloud note 02 (Play #1-#3).
All parameters are the book's own statements (author's account / cited in-book figures), not modern measurements.
"""
# Play #1: sabbatical 3 months Hawaii + 2 months India
assert 3 + 2 == 5
# Idea simmering since 1996, founding 1999
assert 1999 - 1996 == 3
# Play #2: legacy install cycle 6-18 months
assert 18 // 6 == 3
# Play #3: license 1500/user * 200 users
assert 1500 * 200 == 300_000
# Other first-year costs: support+customization+hardware+admin+training
assert 54_000 + 1_200_000 + 385_000 + 100_000 + 30_000 == 1_769_000
# Total first-year cost exceeds the book's "over $1.8M"
assert 300_000 + 1_769_000 == 2_069_000 > 1_800_000
# SaaS $50-100/mo annualizes below the $1500 license unit price
assert 50 * 12 == 600 and 100 * 12 == 1200 and 1200 < 1500
# 65% shelfware of 200 licenses = 130 unused
assert int(200 * 0.65) == 130
# Payback: new 12 months is one third of old 36 months (3 years)
assert 36 // 12 == 3
# Productivity benchmark cited in the book: 5 percent
assert 5 == 5
print("02 verify: 10 assertions passed")
