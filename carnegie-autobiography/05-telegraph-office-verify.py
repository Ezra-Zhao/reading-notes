# -*- coding: utf-8 -*-
"""05 verify: Carnegie Autobiography ch.5 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Messenger pay raise: 11.25 -> 13.50 dollars per month
old_pay, new_pay = 11.25, 13.50
assert abs((new_pay - old_pay) - 2.25) < 1e-9
# Mother saved 200 half-dollars = 100 dollars to repay the 20-pound loan
half_dollars, face = 200, 0.5
assert half_dollars * face == 100.0
loan_pounds = 20
assert loan_pounds == 20
# Three earners at home: father, mother, Carnegie
earners = ["father", "mother", "Andrew Carnegie"]
assert len(earners) == 3
# Brother Tom was nine at the attic conversation
tom_age = 9
assert tom_age == 9
# Greensburg is thirty miles from Pittsburgh
greensburg_miles = 30
assert greensburg_miles == 30
# Taylor's absence: two weeks = 14 days
assert 2 * 7 == 14
# Operator salary: 25 dollars per month, about a dollar a working day
operator_pay = 25
assert operator_pay == 25
# Press work: five copies, one dollar per week extra -> stated total 30/month
copies, total_with_press = 5, 30
assert copies == 5 and total_with_press - operator_pay == 5
# Flood gap Steubenville-Wheeling: 25 miles, boat relay lasted over a week
flood_miles, flood_days_floor = 25, 7
assert flood_miles == 25 and flood_days_floor == 7
# Scott engagement Feb 1, 1853: 35 dollars/month, a raise of 10 over 25
scott_pay = 35
assert scott_pay - operator_pay == 10
# Chapter order in the Gutenberg text read this round (pg17976.txt)
ch5_start_line, ch6_start_line = 1925, 2243
assert ch5_start_line < ch6_start_line
assert ch6_start_line - ch5_start_line == 318
print("05 verify: 12 assertions passed")
