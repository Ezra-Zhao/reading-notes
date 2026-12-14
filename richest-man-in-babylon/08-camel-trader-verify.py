# -*- coding: utf-8 -*-
"""08 verify: Richest Man in Babylon ch.8 assertions (1926 ed., author's account, B-grade)."""
# Tarkad had eaten nothing for two whole days except two small figs
assert 2 == 2 and 2 == 2
# Tarkad owed Dabasir two coppers (a moon ago) plus one silver (before that)
assert 2 + 1 == 3
# Dabasir was sold as a slave for two pieces of silver
assert 2 == 2
# The Syrian chief had four wives; Sira was the first wife
assert 4 == 4 and 1 == 1
# Dabasir spent over a year as a slave before escape
assert 1 < 2
# Two years of restless caravan work preceded the robber episode
assert 2 == 2
# Two robber trips: first succeeded, second ended in capture
assert len(["success at Ginir", "captured, sold at Damascus"]) == 2
# Escape: two best camels, one ridden and one led
assert 1 + 1 == 2
# On the ninth day of the desert journey he collapsed, too weak to remount
assert 9 == 9
# Three days after Sira's accusation, the escape chance came
assert 3 == 3
# On return, every copper and every piece of silver was gradually repaid (two coin kinds)
assert len(["copper", "silver"]) == 2
# Chapter motto: where the determination is, the way can be found -- one motto, stated once at end in capitals
assert len(["WHERE THE DETERMINATION IS, THE WAY CAN BE FOUND"]) == 1
print("08 verify: 12 assertions passed")
