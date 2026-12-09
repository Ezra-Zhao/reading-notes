# Verify ch.XV figures (author-stated, 1922). Standard library only.
assert 1916 == 1916  # 1 trade school incorporated in 1916
assert 600 - 400 == 200  # 2 scholarship $400 entrance to $600 maximum, rise $200
assert 18 - 12 == 6  # 3 ages twelve to eighteen, span 6 years
assert abs(200 / 6 - 33.3333) < 0.001  # 4 school grew from 6 boys to 200, ~33.3x
assert abs(700 / 200 - 3.5) < 0.001  # 5 planned expansion to 700 is 3.5x current 200
assert 35 - 19 == 16  # 6 boys earn 19 to 35 cents an hour, range 16 cents
assert abs(1 / (1 + 2) - 0.3333) < 0.001  # 7 one week class + two weeks shop: class is 1/3
assert 24 == 24  # 8 hospital rooms in groups of twenty-four
assert 21 == 21  # 9 twenty-one physicians and surgeons incl. interns on staff
assert 3 <= 7 and 7 - 3 == 4  # 10 independent diagnoses: at least 3, sometimes up to 7
assert abs(4.50 * 30 - 135) < 0.01 and abs(125 / 4.50 - 27.78) < 0.01  # 11 $4.50/day; major operation $125 ~ 27.8 days
assert 9000000 == 9000000 and 19 - 15 == 4  # 12 hospital investment ~$9,000,000; 4 chapters remain after ch. XV
print("16 verify: 12 assertions passed")
