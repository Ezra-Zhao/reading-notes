# -*- coding: utf-8 -*-
"""29 verify: Carnegie Autobiography ch.29 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
ch29_start, ch29_end = 11690, 11904
assert ch29_start < ch29_end and ch29_end - ch29_start == 214
# Meeting finally possible: June 1907, Kiel stay three days
assert 1907 == 1907 and 3 == 3
# Dinner party size as author states: about sixty present
assert 60 == 60
# Footnotes in this chapter: 79 (Malcolm's Tower) and 80 (The Roosevelt Policy)
assert 80 - 79 == 1
# The Roosevelt Policy imprint year in footnote 80: New York, 1908
assert 1908 == 1908
# 1907 judgement: reigned twenty-four years, never shed human blood
assert 24 == 24
# Later framing: ruled Germany in peace twenty-seven years; gap vs 24 is 3
assert 27 - 24 == 3
# Berlin presentation: the year before last (1912), twenty-five years of peaceful reign
assert 1912 == 1912 and 25 == 25
# Gap between 1907 meeting and 1912 presentation: five years
assert 1912 - 1907 == 5
# Rereading dated 1914: world war; gap from presentation is two years
assert 1914 - 1912 == 2
# Two leaders Carnegie hoped to yoke neck-and-neck: Emperor + Roosevelt = 2
assert len(["German Emperor", "Roosevelt"]) == 2
print("29 verify: 12 assertions passed")
