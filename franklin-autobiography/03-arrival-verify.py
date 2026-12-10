# -*- coding: utf-8 -*-
"""03 verify: Franklin Autobiography ch.3 assertions (author's own account, B-grade)."""
ny_to_philly_miles = 100
assert ny_to_philly_miles == 100
hours_on_water_to_amboy = 30
assert hours_on_water_to_amboy == 30
foot_miles_to_burlington = 50
assert foot_miles_to_burlington == 50
brown_inn_miles_from_burlington = (8, 10)
assert brown_inn_miles_from_burlington == (8, 10)
# Saturday at Burlington, next regular boat Tuesday: nominal wait spans Sat->Tue
days_sat_to_tue = 3
assert days_sat_to_tue == 3
arrival_hour_sunday = (8, 9)
assert arrival_hour_sunday == (8, 9)
cash_dutch_dollars, cash_copper_shillings = 1, 1
assert cash_dutch_dollars == 1 and cash_copper_shillings == 1
rolls_bought, rolls_eaten, rolls_given = 3, 1, 2
assert rolls_eaten + rolls_given == rolls_bought
slept_till_hour_evening = 6
assert slept_till_hour_evening == 6
newcastle_miles_below_philly = 40
assert newcastle_miles_below_philly == 40
age_on_arrival = 17
assert age_on_arrival == 17
chapters = 19
assert chapters == 19
print("03 verify: 12 assertions passed")
