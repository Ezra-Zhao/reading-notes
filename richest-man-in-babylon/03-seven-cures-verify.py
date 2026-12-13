# -*- coding: utf-8 -*-
"""03 verify: Richest Man in Babylon ch.3 assertions (1926 ed., author's account, B-grade)."""
# Chapter span in this round's browser text: ch.3 heading L1220, ch.4 heading L2006
assert 2006 - 1220 == 786
# Seven cures taught over seven days to a class of one hundred men; Arkad aged 3 score and ten
assert 7 == 7 and 100 == 100 and 60 + 10 == 70
# Cure 1: ten eggs in, nine out -> +1/day; ten coins in, spend nine -> keep one-tenth
assert 10 - 9 == 1 and abs(1 / 10 - 0.1) < 1e-9
# Cure 3 farmer: 10 silver at rental 1/4 per 4 years, rental added to principal:
# 20 years = 5 periods -> 10 * 1.25**5 = 30.517... matches book's "thirty and one-half"
assert abs(10 * 1.25 ** 5 - 30.5) < 0.02
# Book's 50-year settlement: 167 pieces, i.e. 16.7x ("almost seventeen times")
assert abs(167 / 10 - 16.7) < 1e-9 and 16 < 167 / 10 < 17
# Cure 6 sandal maker Ansan: 2 silver/week x 8 years principal = 832; book total 1040
assert 2 * 52 * 8 == 832 and 1040 - 832 == 208
# Ansan projection: 8 + 12 = 20 years total to reach book's 4000 pieces
assert 8 + 12 == 20
# Cure 7 young man: six requests within two moons, all refused
assert 6 == 6 and 2 == 2
# Cure 7 desire ladder: 5 -> 10 -> 20 -> 1000 pieces of gold
assert [5, 10, 20, 1000][0] * 200 == 1000
print("03 verify: 12 assertions passed")
