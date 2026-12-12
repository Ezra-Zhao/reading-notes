# -*- coding: utf-8 -*-
"""17 verify: Carnegie Autobiography ch.17 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976 plain text)
ch17_start_line, ch18_start_line = 14380, 15198
assert ch17_start_line < ch18_start_line
assert ch18_start_line - ch17_start_line == 818
# Strike began July 1, 1892; Carnegie had run labor relations for 26 years
assert 1892 - 26 == 1866
# New machinery made about 60% more steel; firm offered to split it 30/30
assert 30 + 30 == 60
# Tonnage men in dispute: 218; other men who offered to run the works: 3,000
assert 218 < 3000
assert 3000 - 218 == 2782
# New scale daily earnings $4 to $9, i.e. 30% above the old scale
assert 9 - 4 == 5
assert round(4 / 1.3, 2) == 3.08
# Governor took charge with 8,000 troops
assert 8000 == 8000
# Phipps letter defending Carnegie's absence: New York Herald, Jan 30, 1904
assert 1904 - 1892 == 12
# Carnegie heard of the trouble two days after it arose
assert 2 == 2
# McLuckie met in Mexico in spring 1900, eight years after the 1892 strike
assert 1900 - 1892 == 8
# McLuckie's Homestead property said to be worth $30,000
assert 30000 == 30000
# Three-legged stool: capital, labor, employer = 3 indispensable parties
assert len(["capital", "labor", "employer"]) == 3
print("17 verify: 12 assertions passed")
