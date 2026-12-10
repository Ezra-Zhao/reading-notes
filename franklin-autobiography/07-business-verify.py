# -*- coding: utf-8 -*-
"""07 verify: Franklin Autobiography ch.7 assertions (author's own account, B-grade)."""
voyage = ((1726, 7, 23), (1726, 10, 11))  # sail'd from Gravesend 23 July 1726; landed Philadelphia 11 Oct
assert voyage == ((1726, 7, 23), (1726, 10, 11))
illness = (2, 21)  # beginning of February 1726/7, just pass'd twenty-first year
assert illness == (2, 21)
hands = (30, 4, 4)  # Meredith thirty; John four years purchased; Webb four years bought
assert hands == (30, 4, 4)
webb = (15, 18)  # quarterly allowance fifteen guineas; not more than eighteen
assert webb == (15, 18)
raise_rule = (1, 3)  # rais'd a shilling every three months
assert raise_rule == (1, 3)
burlington_months = 3  # continu'd there near three months
assert burlington_months == 3
rent = (24, 70)  # twenty-four pounds a year, since known to let for seventy
assert rent == (24, 70)
first_fruits_shillings = 5  # countryman's five shillings, our first-fruits
assert first_fruits_shillings == 5
mickle_multiple = 5  # five times as much for a house
assert mickle_multiple == 5
junto = ("Friday", 3, 1)  # Friday evenings; essay once in three months; queries read the week preceding
assert junto == ("Friday", 3, 1)
quaker_history = (40, 1, 2)  # forty sheets; a sheet a day; two pages reduced to pi, recomposed that night
assert quaker_history == (40, 1, 2)
keimer_paper = (0.75, 90)  # three quarters of a year; at most ninety subscribers
assert keimer_paper == (0.75, 90)
partnership_debt = (100, 100)  # one hundred pounds currency paid; a hundred more due to the merchant
assert partnership_debt == (100, 100)
closing = (100, 30, 1729, 40, 19)  # return 100, give 30 + new saddle; about 1729; Coleman friendship upwards of 40 years; 19 chapters
assert closing == (100, 30, 1729, 40, 19)
print("07 verify: 14 assertions passed")
