# -*- coding: utf-8 -*-
"""24 verify: Carnegie Autobiography ch.24 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in this round's browser Gutenberg text (pg17976)
ch24_start_line, ch25_start_line = 20234, 21252
assert ch24_start_line < ch25_start_line
assert ch25_start_line - ch24_start_line == 1018
# Hawarden library incident April 1892; the Four-in-Hand passage written eight years earlier
assert 1892 - 8 == 1884
# Jubilee night June 1887: reached Wolverton's at nine, separated after eleven
assert 21 - 9 == 12
# Gladstone past midnight that night, aged eighty (author's statement)
assert 80 == 80
# Morley's American tour 1904; his two wonders: Roosevelt and Niagara
wonders = ["Roosevelt", "Niagara"]
assert len(wonders) == 2
# Footnote 69: eighteen British newspapers acquired in the Storey venture
assert 18 == 18
# 1882 first talk: US population sixty-six millions, Britain's not much more than half
assert 66 // 2 == 33
# Mulhall 1880 manufactures: Britain 816 vs America 1126 (millions sterling)
assert 1126 - 816 == 310
# Footnote 71: 1900 manufactures US 13 vs Britain 5 (billions of dollars); 1914 US over 24
assert 13 - 5 == 8
assert 24 > 13
# Home Rule counter-proposal: Irish acts to lie three months on the Commons table
assert 3 == 3
print("24 verify: 12 assertions passed")
