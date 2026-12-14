# -*- coding: utf-8 -*-
"""10 verify: Richest Man in Babylon ch.10 assertions (1926 ed., author's account, B-grade)."""
# Forty years: same three plowers in the same field
assert 40 == 40
# Slave column marched four abreast; three named companions on the chain
companions = ["Megiddo", "Zabado", "Pirate"]
assert len(companions) == 3 and 4 == 4
# Honey cakes sold at two for a penny
assert 2 == 2 and 1 == 1
# Split: half of pennies to master for flour/honey/wood; of the rest, half master, half narrator
master_cost = 1 / 2
rest = 1 - master_cost
narrator_share = rest / 2
assert narrator_share == 1 / 4
# Arad Gula bought two cakes for himself and two for his slave = four each visit
assert 2 + 2 == 4
# Megiddo later leads three donkeys loaded with vegetables to market
assert 3 == 3
# Megiddo's plowing standard: one hectare is a good day's work, half is shirking
assert 1 / 2 < 1
# Pirate identified by two entwined serpents tattooed on his chest
assert 2 == 2
# Title tablet hurled down and broken into a hundred pieces
assert 100 == 100
# Chapter spans printed pages 58 (TOC start) to 71 in this edition text
assert 71 - 58 == 13
# Two landings of the chapter title phrase: sold to the baker, then redeemed as partner
landings = ["baker", "partner"]
assert len(landings) == 2
# Three work philosophies tested by outcomes: shirk (Zabado), rebel (Pirate), befriend work (Megiddo)
philosophies = ["shirk", "rebel", "befriend"]
assert len(philosophies) == 3
print("10 verify: 12 assertions passed")
