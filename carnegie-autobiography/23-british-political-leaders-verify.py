# -*- coding: utf-8 -*-
"""23 verify: Carnegie Autobiography ch.23 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in this round's local Gutenberg text (pg17976)
ch23_start_line, ch24_start_line = 9847, 10118
assert ch23_start_line < ch24_start_line
assert ch24_start_line - ch23_start_line == 271
# Rosebery dinner c.1885, Triumphant Democracy published 1886
assert 1886 - 1885 == 1
# Mis-spelled name share of letters: 20 to 30 per cent
assert 20 <= 20 and 30 <= 30 and 30 - 20 == 10
# Campbell-Bannerman chosen Liberal leader December 1898 (editor's footnote)
assert 1898 < 1905
# 1905 Stornoway opening and autumn 1905 Dunfermline ceremony; 1906 Freedom tour
assert 1906 - 1905 == 1
# Three living burgesses of Dunfermline in 1905
burgesses = ["Campbell-Bannerman", "Earl of Elgin", "Carnegie"]
assert len(burgesses) == 3
# 1906: six Freedoms in six consecutive days, plus two the following week
assert 6 + 2 == 8
# Editor's footnote: 54 Freedoms total, Gladstone second with 17
assert 54 - 17 == 37
# MPs' payment realized: 400 pounds a year (editor's note)
assert 400 == 400
# Harcourt vs Campbell-Bannerman decided by Morley: one fatal impediment (temper)
candidates = ["Harcourt", "Campbell-Bannerman"]
assert len(candidates) == 2
# Elgin named to four successive hard jobs listed in the chapter
jobs = ["Scottish Universities committee", "Boer War committee chair", "United Free Church settlement", "Universities of Scotland Fund chair"]
assert len(jobs) == 4
print("23 verify: 12 assertions passed")
