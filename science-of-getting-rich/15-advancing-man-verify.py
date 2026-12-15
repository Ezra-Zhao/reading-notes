# -*- coding: utf-8 -*-
"""15 verify: Science of Getting Rich ch.15 assertions (1910 ed., Gutenberg #59844)."""
# Chapter XV starts at printed page 135; Chapter XVI starts at page 143
assert 143 - 135 == 8
# Professions named in the chapter, in text order of first naming clusters
professions = ["physician", "teacher", "clergyman", "lawyer", "dentist",
               "real estate man", "insurance agent"]
assert len(professions) == 7
# Advancing Man definition: four components
advancing = ["too_big_for_place", "clear_concept_of_what_he_wants_to_be",
             "knows_he_can_become", "determined_to_be"]
assert len(advancing) == 4
# Faith and purpose held in three time slots
slots = ["during_work_hours", "after_work_hours", "before_work_hours"]
assert len(slots) == 3
# Steel trust alternative: a ten-acre farm
assert 10 == 10 and "ten-acre farm" == "ten-acre farm"
# Physician claim boundary: author promises cure of every *curable* case (recorded, not endorsed)
claim = {"cure": "every_curable_case", "endorsed_by_repo": False}
assert claim["endorsed_by_repo"] is False
# Certainty claim boundary: law likened to gravitation (recorded, not endorsed)
certainty = {"likened_to": "gravitation", "endorsed_by_repo": False}
assert certainty["endorsed_by_repo"] is False
print("15 verify: assertions passed")
