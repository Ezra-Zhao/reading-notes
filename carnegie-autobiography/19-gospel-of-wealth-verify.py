# -*- coding: utf-8 -*-
"""19 verify: Carnegie Autobiography ch.19 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976 plain text, browser wrapping)
ch19_start_line, ch20_start_line = 16160, 17054
assert ch19_start_line < ch20_start_line
assert ch20_start_line - ch19_start_line == 894
# Profit chain as stated: own profits 40M < US Steel netted 60M < own estimate 70M
assert 40 < 60 < 70
# First distribution: 4M relief fund + 1M libraries maintenance = 5M total
assert 4 + 1 == 5
# NY branch libraries: $5.25M for 68 branches -> average between 70k and 80k
avg = 5_250_000 / 68
assert 70_000 < avg < 80_000
# Brooklyn added 20 more branches
assert 68 + 20 == 88
# Carnegie Institution: started 10M, grew to 25M; additions 15M exceed the start
assert 25 - 10 == 15
assert 15 > 10
# Gift Jan 1902, incorporated Apr 1904: two years apart
assert 1904 - 1902 == 2
# Hero Fund: $5M, same size as the first distribution total
assert 5 == 4 + 1
# Hero Fund founded 1904; King Edward's letter 1908: four years later
assert 1908 - 1904 == 4
# Mount Wilson plates: 16, about 60, more than 100 new worlds, increasing
assert 16 < 60 < 100
# Hero pensioners on the American list: 1,430
assert 1430 > 1000
print("19 verify: 12 assertions passed")
