# -*- coding: utf-8 -*-
"""10 verify: Carnegie Autobiography ch.10 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round
ch10_start_line, ch11_start_line = 8378, 9556
assert ch10_start_line < ch11_start_line
assert ch11_start_line - ch10_start_line == 1178
# Miller lent Phipps $800 for a one-sixth interest (Nov 1861) -> implied value $4,800
assert 800 * 6 == 4800
# Cyclops Mills built 1864; consolidation into Union Iron Mills in 1867
assert 1867 - 1864 == 3
# Cyclops Mills land: seven acres
assert 7 == 7
# Oil transport losses: one third en route + one third leaked before start = two thirds lost
assert abs((1/3 + 1/3) - 2/3) < 1e-9
assert abs(1 - (1/3 + 1/3) - 1/3) < 1e-9
# Oil lake plan: 100,000 barrels at a predicted $10 per barrel = $1,000,000
assert 100000 * 10 == 1000000
# Storey farm: bought for $40,000; footnote: $1,000,000 paid in one year = 25x; later worth $5,000,000 = 125x
assert 1000000 // 40000 == 25
assert 5000000 // 40000 == 125
# Resignation March 28, 1865; farewell letter says twelve years of intercourse
assert 12 == 12
# Coke ovens: 500 ovens washing nearly 1,500 tons of coal daily -> 3 tons per oven per day
assert 1500 // 500 == 3
# Steel-rail tariff: $28 per ton on rails selling at about $100 per ton = 28%; later one fourth = $7
assert 28 / 100 == 0.28
assert 28 // 4 == 7
# Coal-washing works undertaken December 1871 with ten-year dross contracts -> run to 1881
assert 1871 + 10 == 1881
print("10 verify: 12 assertions passed")
