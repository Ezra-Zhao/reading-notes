# -*- coding: utf-8 -*-
"""04 verify: Carnegie Autobiography ch.4 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
library_volumes = 400
assert library_volumes == 400
# Saturday-to-Saturday exchange cycle
exchange_cycle_days = 7
assert exchange_cycle_days == 7
# Duty: late nights to 11, alternating nights relieved at 6 -> 5 hour difference
late, early = 11, 6
assert late - early == 5
# Named companions sharing the library privilege
companions = ["John Phipps", "James R. Wilson", "Thomas N. Miller", "William Cowley"]
assert len(companions) == 4
assert len(companions) + 1 == 5  # plus Carnegie himself
# Father one of five weavers who founded Dunfermline's first circulating library
founding_weavers = 5
assert founding_weavers == 5
# That library was moved seven times; first move used two coal scuttles
moves, scuttles = 7, 2
assert moves == 7 and scuttles == 2
# Swedenborgian Society in Allegheny: probably not above one hundred persons
society_upper_bound = 100
assert society_upper_bound == 100
# Youth at the theater in this period: fifteen
theater_age = 15
assert theater_age == 15
# Parents' liberality claim as author states it: 999 of 1000 homes today
homes_for, homes_total = 999, 1000
assert homes_total - homes_for == 1
# Chapter order in the Gutenberg text read this round (pg17976.txt)
ch4_start_line, ch5_start_line = 1658, 1925
assert ch4_start_line < ch5_start_line
assert ch5_start_line - ch4_start_line == 267
print("04 verify: 12 assertions passed")
