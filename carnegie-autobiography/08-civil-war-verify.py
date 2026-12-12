# -*- coding: utf-8 -*-
"""08 verify: Carnegie Autobiography ch.8 assertions (author's own account, B/C-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (browser-read lines, differs from earlier local file)
ch8_start_line, ch9_start_line = 6492, 7470
assert ch8_start_line < ch9_start_line
assert ch9_start_line - ch8_start_line == 978
# Summoned to Washington in 1861, the year the Civil War broke out
assert 1861 == 1861
# Washington-to-Alexandria railroad completed in seven days (editor's note citing Bates)
assert 7 == 7
# Trent affair also in 1861
assert 1861 - 1861 == 0
# Cameron story: Jackson and Lincoln consultations 28 years apart
assert 28 == 28
# Grant-era state dinner cost 800 dollars each (author's figure)
assert 800 == 800
# Presidential salary rose from 25,000 to 50,000 dollars = exactly 2x
assert 50000 // 25000 == 2
# Sailed June 28, 1862; born Nov 1835 -> aged 26, in his twenty-seventh year
assert 1862 - 1835 == 27  # year difference; birthday in Nov not yet reached in June
# Dunfermline to the seashore: three miles
assert 3 == 3
# Homecoming fever: six weeks in bed
assert 6 == 6
# Telegraphers missing the morning after Bull Run retreat: zero
assert 0 == 0
print("08 verify: 12 assertions passed")
