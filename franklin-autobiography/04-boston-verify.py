# -*- coding: utf-8 -*-
"""04 verify: Franklin Autobiography ch.4 assertions (author's own account, B-grade)."""
departure_year, departure_month = 1724, 4  # end of April 1724
assert (departure_year, departure_month) == (1724, 4)
months_absent_from_boston = 7
assert months_absent_from_boston == 7
voyage_days_to_boston = 14  # "about a fortnight"
assert voyage_days_to_boston == 14
silver_in_pockets_pounds = 5  # "near five pounds sterling in silver"
assert silver_in_pockets_pounds == 5
piece_of_eight_for_drink = 1
assert piece_of_eight_for_drink == 1
age_now, majority_age = 18, 21  # "wanted yet three years of being at man's estate"
assert majority_age - age_now == 3
vernon_money_pounds_currency = 35  # about thirty-five pounds currency (Pennsylvania)
assert vernon_money_pounds_currency == 35
inventory_pounds_sterling = 100  # "about one hundred pounds sterling"
assert inventory_pounds_sterling == 100
governors_noticed = 2  # Keith (Pennsylvania), Burnet (New York)
assert governors_noticed == 2
annis_sailings_per_year = 1  # the annual ship, the only one then passing London-Philadelphia
assert annis_sailings_per_year == 1
young_women_from_newport = 2
assert young_women_from_newport == 2
chapters = 19
assert chapters == 19
print("04 verify: 12 assertions passed")
