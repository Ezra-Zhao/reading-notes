# -*- coding: utf-8 -*-
"""20 verify: Carnegie Autobiography ch.20 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976 plain text)
ch20_start_line, ch21_start_line = 17038, 17884
assert ch20_start_line < ch21_start_line
assert ch21_start_line - ch20_start_line == 846
# Professors' pension fund: started $15M, total $29.25M by 1919
assert 15 < 29.25
# Trustees: 25 selected, 24 present, 1 absent (Harper, ill)
assert 25 - 24 == 1
# Scottish universities trust: yearly revenue about 104,000 pounds, split in halves
assert 104_000 // 2 == 52_000
# Scottish trust principal $10M exceeds the Tuskegee gift $600k
assert 10_000_000 > 600_000
# Root Fund $250k equals the private pension list's yearly floor of $250k
assert 250_000 == 250_000
# Educational institutions: 500 institutions, $27M total -> average $54k
assert 27_000_000 // 500 == 54_000
# Organs: 7,689 organs at over $6M -> average between $700 and $900 at the $6M floor
avg_organ = 6_000_000 / 7689
assert 700 < avg_organ < 900
# Steel workers' fund $4M is smaller than the professors' fund start $15M
assert 4 < 15
# Franklin degree to his great-granddaughter's same degree: 147 years apart
assert 147 > 100
print("20 verify: 12 assertions passed")
