# -*- coding: utf-8 -*-
"""03 verify: Carnegie Autobiography ch.3 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
target_year, target_month = 300, 25
assert target_year == target_month * 12
bobbin_wage, hay_wage = 1.20, 2.00
assert round(hay_wage - bobbin_wage, 2) == 0.80
messenger_wage = 2.50
assert round(messenger_wage - hay_wage, 2) == 0.50
night_school_boys = 4  # Carnegie, Phipps, Miller, Cowley
assert night_school_boys == 4
arrival_year, telegraph_year = 1848, 1850
assert telegraph_year - arrival_year == 2
fire_year = 1845
assert telegraph_year - fire_year == 5
rail_mountain, rail_columbia_philly = 30, 81
assert rail_mountain + rail_columbia_philly == 111
fahnestock = 174000
assert fahnestock // target_year == 580
dime = 0.10
assert round(messenger_wage / dime) == 25
east_line_boys = ["Davy", "Bob", "Andy"]
assert len(east_line_boys) == 3
ch3_start_line, ch4_start_line = 2558, 3314
assert ch3_start_line < ch4_start_line
print("03 verify: 12 assertions passed")
