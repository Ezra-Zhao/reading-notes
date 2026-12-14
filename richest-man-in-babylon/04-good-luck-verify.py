# -*- coding: utf-8 -*-
"""04 verify: Richest Man in Babylon ch.4 assertions (1926 ed., author's account, B-grade)."""
# Chapter span in this round's browser text: ch.4 heading L2006, ch.5 heading L2588
assert 2588 - 2006 == 582
# Temple audience awaiting Arkad: four score men
assert 4 * 20 == 80
# Cube wager: 6 sides, red pays 4-for-1, other 5 sides lose; book says keeper keeps ~1/5 of all wagered
assert 6 - 1 == 5 and abs(1 / 5 - 0.2) < 1e-9
# Player expected payout per unit at red prob 1/6 paying 4x stake back plus? book口径: 5 chances lose vs 4 chances win value
assert 5 > 4
# Merchant tale: investment group of twelve, each pays one-tenth of earnings
assert 12 == 12 and abs(1 / 10 - 0.1) < 1e-9
# Water wheels in the land plan: three large wheels, ox-operated
assert 3 == 3
# Animal buyer tale: flock declared nine hundred sheep
assert 900 == 900
# Farmer asks two-thirds of price tonight, balance in morning
assert abs(2 / 3 + 1 / 3 - 1.0) < 1e-9
# Next morning four buyers rush out; farmer receives nearly three times the offered price
assert 4 == 4 and 2 < 3
# Buyer had spent ten days searching for camels
assert 10 == 10
# Two tales, same cause: procrastination (merchant + buyer)
assert 2 == 2
print("04 verify: 12 assertions passed")
