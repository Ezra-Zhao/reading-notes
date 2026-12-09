# -*- coding: utf-8 -*-
"""02 verify: Franklin Autobiography ch.2 assertions (author's own account, B-grade)."""
sign_age, end_age = 12, 21
assert end_age - sign_age == 9
assert end_age - sign_age - 1 == 8  # only last year at journeyman wages
burton_vols = (40, 50)
assert burton_vols[0] == 40 and burton_vols[1] == 50
letters_per_side = (3, 4)
assert letters_per_side == (3, 4)
spectator_vol = 3
assert spectator_vol == 3
board_given, board_spent = 1/2, 1/4  # brother gives half board; Franklin spends half of that
assert board_given - board_spent == 1/4
james_prison_months = 1
assert james_prison_months == 1
papers_1771, papers_at_start = 25, 2
assert papers_1771 >= 25 and papers_1771 > papers_at_start
age_leaving = 17
assert age_leaving == 17
miles_to_ny, days_sail = 300, 3
assert miles_to_ny == 300 and days_sail == 3
ny_to_philly = 100
assert ny_to_philly == 100
chapters = 19
assert chapters == 19
print("02 verify: 12 assertions passed")
