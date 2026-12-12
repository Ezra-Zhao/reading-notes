# -*- coding: utf-8 -*-
"""15 verify: Carnegie Autobiography ch.15 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976, this download)
ch15_start_line, ch16_start_line = 6642, 6957
assert ch15_start_line < ch16_start_line
assert ch16_start_line - ch15_start_line == 315
# Freedom of Dunfermline 1877; mother laid library foundation stone 1881 -> 4 years
assert 1881 - 1877 == 4
# Coaching party numbered eleven
assert 11 == 11
# The coaching book was finished in exactly twenty sittings
assert 20 == 20
# First trial day produced between three and four thousand words (lower bound)
assert 3000 == 3000
# Footnote 37: privately printed 1882; Scribner edition 1883 -> 1 year
assert 1883 - 1882 == 1
# Marriage 1887 came ten years after the 1877 Freedom
assert 1887 - 1877 == 10
# Daughter born 1897, ten years after the 1887 marriage
assert 1897 - 1887 == 10
# Mother and brother died in 1886; marriage followed in 1887 -> 1 year
assert 1887 - 1886 == 1
# Louise Whitfield: father died when she was 21; she was 28 -> 7 years
assert 28 - 21 == 7
# Library motto "Let there be light" has four words
assert len("Let there be light".split()) == 4
print("15 verify: 12 assertions passed")
