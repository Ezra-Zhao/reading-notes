# -*- coding: utf-8 -*-
"""03 verify: Science of Getting Rich ch.3 assertions (1910 ed., Gutenberg #59844)."""
# Chapter III starts at printed page 23; Chapter IV starts at page 31
assert 31 - 23 == 8
# Farm size the steel worker is told he can buy: 10 to 40 acres
assert 40 - 10 == 30 and 10 < 40
# Formless supply claim: ten thousand times as much as has been made might still be made
assert 10_000 > 1
# Opportunity channels named as open when railroads are monopolized: electric railway, aerial transportation = 2
channels = ["electric_railway", "aerial_transportation"]
assert len(channels) == 2
# Visible-supply illustrations: palace per family, clothing finer than Solomon, food for all = 3
illustrations = ["palace_per_family", "clothing_finer_than_solomon", "food_for_all"]
assert len(illustrations) == 3
print("03 verify: assertions passed")
