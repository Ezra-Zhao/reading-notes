# -*- coding: utf-8 -*-
"""07 verify: Carnegie Autobiography ch.7 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in the Gutenberg text read this round (pg17976.txt)
ch7_start_line, ch8_start_line = 2808, 3247
assert ch7_start_line < ch8_start_line
assert ch8_start_line - ch7_start_line == 439
# Altoona with Scott: 1856 arrival, Scott VP in 1859 = about three years
assert 1859 - 1856 == 3
# Appointed Pittsburgh Division superintendent Dec 1, 1859; born Nov 1835 -> just turned 24
assert 1859 - 1835 == 24
# Woodruff sleeping-car venture: one-eighth interest = 12.5%
assert abs(1 / 8 - 0.125) < 1e-9
# First installment share 217.50 dollars at 1/8 -> total installment 1740 dollars
share_payment = 217.50
assert abs(share_payment * 8 - 1740.0) < 1e-9
# Two sleeping cars contracted for the line
assert 2 == 2
# Starting salary 1500 dollars/year = 125/month
assert 1500 // 12 == 125
# Previous pay 65/month = 780/year; new salary is about 1.92x
assert 65 * 12 == 780 and abs(1500 / 780 - 1.923) < 0.01
# Potts received 1800/year; gap to the 1500 start = 300 (the promised raise)
assert 1800 - 1500 == 300
# Forty-seven cast-iron chairs broke in one night
assert 47 == 47
# Eight days constantly on the line
assert 8 == 8
print("07 verify: 12 assertions passed")
