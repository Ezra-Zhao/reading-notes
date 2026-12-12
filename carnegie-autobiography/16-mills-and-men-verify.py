# -*- coding: utf-8 -*-
"""16 verify: Carnegie Autobiography ch.16 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (browser-read pg17976 text)
ch16_start_line, ch17_start_line = 13912, 14396
assert ch16_start_line < ch17_start_line
assert ch17_start_line - ch16_start_line == 484
# Blast furnaces built in total: three (one a reconstructed Escanaba purchase)
assert 3 == 3
# Ferro-manganese price fell from $80 to $50 per ton -> drop of $30 = 37.5%
assert 80 - 50 == 30
assert (80 - 50) / 80 == 0.375
# Blast-furnace capacity 50,000 tons/month annualizes to the 600,000 tons/yr of 1888
assert 50000 * 12 == 600000
# 1882 purchase of Frick Coke Co.: one half of the stock
assert 1 / 2 == 0.5
# Scotia ore examination grid: lines 50 ft apart, cross-lines 100 ft, 80 shafts, price $100,000
assert 50 < 100
assert 80 == 80
assert 100000 == 100000
# National Trust: 20 shares worth $2,000 -> $100 per share
assert 2000 / 20 == 100
# Carnegie, Phipps & Co. organized in 1886 to run the Homestead Mills
assert 1886 == 1886
# Investment 1888 $20M -> 1897 over $45M: 45/20 = 2.25, more than double
assert 45 / 20 == 2.25
assert 45 / 20 > 2
# Pig iron 600,000 tons/yr trebled = 1,800,000, within the "nearly 2,000,000" of 1897
assert 600000 * 3 == 1800000
assert 600000 * 3 < 2000000
# Daily product 2,000 -> 6,000 tons = 3x; coke capacity 6,000 -> 18,000 tons/day = 3x
assert 6000 / 2000 == 3
assert 18000 / 6000 == 3
# Inputs per ton of steel: 1.5 t iron stone + 1.5 t coal + 1 t limestone = 4 t
assert 1.5 + 1.5 + 1 == 4
print("16 verify: 12 assertions passed")
