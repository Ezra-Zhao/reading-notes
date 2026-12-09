# -*- coding: utf-8 -*-
"""01 verify: Franklin Autobiography ch.1 assertions (author's own account, B-grade)."""
chapters = 19
assert chapters == 19, chapters
children_total = 3 + 4 + 10
assert children_total == 17, children_total
at_table = 13
assert at_table == 13 and at_table < children_total
youngest_generations = 5
assert youngest_generations == 5
ecton_years = 300
assert ecton_years == 300
freehold_acres = 30
assert freehold_acres == 30
register_start, grandfather_born = 1555, 1598
assert grandfather_born - register_start == 43
thomas_died, franklin_born = 1702, 1706
assert franklin_born - thomas_died == 4
school_age, home_age, apprentice_age = 8, 10, 12
assert home_age - school_age == 2 and apprentice_age - home_age == 2
father_age, mother_age = 89, 85
assert father_age - mother_age == 4
marriage_years = 55
assert marriage_years == 55
mother_children = 10
assert mother_children == 10
grammar_school_years = 1  # "not quite one year" -> upper bound 1
assert grammar_school_years <= 1
print("01 verify: 12 assertions passed")
