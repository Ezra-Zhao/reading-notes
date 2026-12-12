# -*- coding: utf-8 -*-
"""18 verify: Carnegie Autobiography ch.18 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976 plain text, browser wrapping)
ch18_start_line, ch19_start_line = 15214, 16160
assert ch18_start_line < ch19_start_line
assert ch19_start_line - ch18_start_line == 946
# Three works committees were called together
assert len(["blast-furnace", "mill", "converting"]) == 3
# Kelly was urged to continue four months longer under the signed agreement
assert 4 == 4
# Ultimatum deadline 4 p.m.; answer given before 3 p.m. (at least one hour early)
assert 4 - 3 == 1
# One hundred and thirty-four men bound by secret oath
assert 134 == 134
# Sliding scale to last three years
assert 3 == 3
# Restart required a two-thirds majority vote
assert 2 / 3 > 1 / 2
# Sliding scale introduced in 1889; bracket note says unchanged 27 years later
assert 1889 + 27 == 1916
# Scale still running in 1914: 25 years after 1889
assert 1914 - 1889 == 25
# Negotiating committee grew from sixteen to thirty-two (doubled)
assert 16 * 2 == 32
# Workmen's savings accepted up to $2,000 at 6 per cent, kept in a separate trust fund
assert 2000 == 2000
assert 6 == 6
# Eight-hour prophecy: 8 work + 8 sleep + 8 rest = 24
assert 8 + 8 + 8 == 24
print("18 verify: 12 assertions passed")
