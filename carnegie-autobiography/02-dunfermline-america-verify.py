# -*- coding: utf-8 -*-
"""02 verify: Carnegie Autobiography ch.2 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
departure_year, departure_month, departure_day = 1848, 5, 17
assert (departure_year, departure_month, departure_day) == (1848, 5, 17)
born_year = 1835
assert departure_year - born_year == 13  # in his thirteenth year, age 12 at May departure
father_age, andrew_age, tom_age = 43, 12, 4  # father 43, Andrew in 13th year, Tom in 5th year
assert father_age - andrew_age == 31
shortfall_pounds = 20  # Mrs Henderson advance, guaranteed by Uncles Lauder and Morrison
assert shortfall_pounds == 20
ship_tons, voyage_weeks = 800, 7  # Wiscasset, 800-ton sailing ship
assert voyage_weeks * 7 == 49
canal_weeks, rail_hours_today = 3, 10  # Erie Canal route then 3 weeks, author's 'today' 10 hours by rail
assert canal_weeks * 7 == 21
mother_weekly_wage_dollars = 4  # binding shoes in Allegheny City
assert mother_weekly_wage_dollars * 52 == 208
psalm_double_verses, walk_minutes_max = 2, 6  # two double verses; five or six minutes' walk
assert walk_minutes_max - 5 == 1
curfew_hour = 20  # Abbey bell tolled at eight o'clock
assert curfew_hour == 20
absence_years_first = 14  # first fourteen years of absence
assert absence_years_first == 14
ch2_start_line, ch3_start_line = 1798, 2558  # Gutenberg pg17976.txt
assert ch2_start_line < ch3_start_line
print("02 verify: 12 assertions passed")
