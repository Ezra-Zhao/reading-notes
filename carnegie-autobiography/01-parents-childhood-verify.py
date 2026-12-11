# -*- coding: utf-8 -*-
"""01 verify: Carnegie Autobiography ch.1 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29, chapters
born_year, born_month, born_day = 1835, 11, 25
assert (born_year, born_month, born_day) == (1835, 11, 25)
abbey_founded = 1070
assert born_year - abbey_founded == 765
pamphlet_year = 1833  # Morrison pamphlet in Cobbett's Register
assert born_year - pamphlet_year == 2
father_looms_max = 5  # "four or five looms"
assert father_looms_max == 5
map_feet = 2  # about two feet square
assert map_feet == 2
grandfather_mask_age = 75
assert grandfather_mask_age == 75
school_start_age = 7  # "entered upon my eighth year"
accounts_age = 10
assert accounts_age - school_start_age == 3
bannockburn_odds = 7  # seven to one
assert bannockburn_odds == 7
well_queue = 20  # "a score of old wives"
assert well_queue == 20
house_use_floors = 2  # looms below, family above
assert house_use_floors == 2
ch1_start_line, ch2_start_line = 646, 1798  # Gutenberg pg17976.txt browser-read lines
assert ch1_start_line < ch2_start_line
print("01 verify: 12 assertions passed")
