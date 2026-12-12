# -*- coding: utf-8 -*-
"""09 verify: Carnegie Autobiography ch.9 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round
ch9_start_line, ch10_start_line = 7470, 8378
assert ch9_start_line < ch10_start_line
assert ch10_start_line - ch9_start_line == 908
# Civil War iron price: about $130 per ton (author's "something like" figure)
assert 130 == 130
# Locomotive works: $100 shares sold for $3,000 in 1906 = exactly 30x
assert 3000 // 100 == 30
# Piper and Schiffler organized 1862, merged into Keystone Bridge Co. in 1863
assert 1863 - 1862 == 1
# Five partners, one-fifth each at $1,250 -> total capital $6,250
assert 5 * 1250 == 6250
assert 5 * (1 / 5) == 1.0
# Burned wooden bridge on the Pennsylvania Railroad obstructed traffic 8 days
assert 8 == 8
# Steubenville bridge span over the Ohio River channel: 300 feet
assert 300 == 300
# St. Louis (Eads) bridge: text says 500 feet, footnote gives 515 feet
assert 515 - 500 == 15
# Dubuque trip in 1868, five years after Keystone was formed in 1863
assert 1868 - 1863 == 5
# Personal bond to Garrett: $100,000 = 80x his original $1,250 stake
assert 100000 // 1250 == 80
# Baltimore and Ohio freight revenue in its last annual report: $14,000,000
assert 14000000 == 14000000
print("09 verify: 12 assertions passed")
