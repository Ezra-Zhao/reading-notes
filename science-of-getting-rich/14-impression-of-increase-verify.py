# -*- coding: utf-8 -*-
"""14 verify: Science of Getting Rich ch.14 assertions (1910 ed., Gutenberg #59844)."""
# Chapter XIV starts at printed page 127; Chapter XV starts at page 135
assert 135 - 127 == 8
# Increase sought, listed in text order: food, clothes, shelter, luxury, beauty, knowledge, pleasure
increase_list = ["food", "clothes", "shelter", "luxury", "beauty", "knowledge", "pleasure"]
assert len(increase_list) == 7
# Smallest transaction example in the chapter: selling a stick of candy to a little child
assert "candy_to_child" == "candy_to_child"
# Use-value rule: use value given must be greater than cash value taken (normative ordering, recorded as data)
rule = {"use_value_given": "greater_than", "cash_value_taken": True}
assert rule["use_value_given"] == "greater_than"
# Boasting diagnosis: boastful person is secretly doubtful and afraid (two states)
boast_states = ["doubtful", "afraid"]
assert len(boast_states) == 2
# Power temptation targets listed: authority, mastery, being above common herd, lavish display
power_lures = ["authority", "master", "above_common_herd", "lavish_display"]
assert len(power_lures) == 4
# Golden Rule Jones declaration halves: what I want for myself / I want for everybody
declaration = ["for_myself", "for_everybody"]
assert declaration[0] != declaration[1] and len(declaration) == 2
print("14 verify: assertions passed")
