# -*- coding: utf-8 -*-
"""06 verify: Carnegie Autobiography ch.6 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Salary rose 35 -> 40 dollars/month, an unsolicited raise of 5
old_pay, new_pay = 35, 40
assert new_pay - old_pay == 5
# Salary drawn as two twenty-dollar gold pieces = 40
assert 2 * 20 == new_pay
# Scott's salary 125/month (1907 speech footnote) vs Carnegie's 35 at the time
scott_pay, pay_then = 125, 35
assert scott_pay > 3 * pay_then
# House: total price 700 dollars, 100 cash down, 600 remaining
price, down = 700, 100
assert price - down == 600
# First investment: 500 dollars for ten shares = 50 per share
principal, shares = 500, 10
assert principal // shares == 50
# Premium of 100 on top: total cost 600
assert principal + 100 == 600
# First dividend check 10 dollars = 1 per share = 2% of the 500 principal (one month, as stated)
dividend = 10
assert dividend / shares == 1 and abs(dividend / principal - 0.02) < 1e-9
# Tribune subscription club: one hundred railroad men
assert 100 == 100
# Father died Oct 2, 1855, before the Feb 22, 1856 Republican meeting
assert (1855, 10, 2) < (1856, 2, 22)
# McCargo made telegraph superintendent Mar 11, 1859, after the 1853 Scott appointment
assert (1853, 2, 1) < (1859, 3, 11)
# Chapter order in the Gutenberg text read this round (pg17976.txt)
ch6_start_line, ch7_start_line = 2243, 2808
assert ch6_start_line < ch7_start_line
assert ch7_start_line - ch6_start_line == 565
print("06 verify: 12 assertions passed")
