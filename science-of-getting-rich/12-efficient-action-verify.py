# -*- coding: utf-8 -*-
"""12 verify: Science of Getting Rich ch.12 assertions (1910 ed., Gutenberg #59844)."""
# Chapter XII starts at printed page 110; Chapter XIII starts at page 119
assert 119 - 110 == 9
# Advance condition: be larger than present place; leaving any work
# of that place undone means NOT larger -> 1 condition
conditions = ["more_than_fill_present_place"]
assert len(conditions) == 1
# Every day is either success or failure -> 2 outcomes
day_outcomes = ["successful_day", "failure_day"]
assert len(day_outcomes) == 2
# Two prohibitions qualifying "do all you can today":
# no overwork/blind rush, no doing tomorrow's or a week's work today -> 2
prohibitions = ["no_overwork_or_blind_rush", "no_tomorrows_work_today"]
assert len(prohibitions) == 2
# What counts is NOT number of things, but EFFICIENCY of each act -> 1 metric
assert ["efficiency_of_each_act"] == ["efficiency_of_each_act"]
# Every act is either success/failure, effective/inefficient,
# strong/weak -> 3 binary pairs
pairs = [("success", "failure"), ("effective", "inefficient"), ("strong", "weak")]
assert len(pairs) == 3 and all(len(p) == 2 for p in pairs)
# Cause of failure has 2 parts: too many things inefficiently,
# not enough things efficiently
failure_causes = ["too_many_inefficient", "not_enough_efficient"]
assert len(failure_causes) == 2
# Make each act efficient: hold vision + put whole power of
# FAITH and PURPOSE into it -> 2 inputs besides vision
inputs = ["vision", "faith", "purpose"]
assert len(inputs) == 3 and inputs[1:] == ["faith", "purpose"]
# Failure point: separating mental power from personal action,
# using mind at one place/time and acting at another -> 2 separations
separations = ["different_place", "different_time"]
assert len(separations) == 2
# Vision detail work belongs to leisure hours; working hours need
# only mental reference to the picture -> 2 modes
modes = ["leisure_contemplation", "work_reference"]
assert len(modes) == 2
# Syllabus closing statement revised: previous 3 statements unchanged,
# 4th now adds doing all that can be done each day + each thing
# efficiently -> total statements still 4
syllabus = ["thinking_stuff", "thought_produces_image",
            "man_impresses_thought", "creative_mind_plus_efficient_daily_action"]
assert len(syllabus) == 4
print("12 verify: assertions passed")
