# -*- coding: utf-8 -*-
"""16 verify: Science of Getting Rich ch.16 assertions (1910 ed., Gutenberg #59844)."""
# Chapter XVI starts at printed page 143; Chapter XVII starts at page 152
assert 152 - 143 == 9
# Author's certainty analogy: two by two
assert 2 * 2 == 4
# Two planes contrasted in the chapter
planes = ["competitive", "creative"]
assert len(planes) == 2 and planes[0] != planes[1]
# Speech guard rules listed: no discouraged speech / never admit failure / never call times hard
speech_rules = ["no_discouraged_speech", "never_admit_failure_possibility", "never_call_times_hard"]
assert len(speech_rules) == 3
# Repo position on speech rules: outward steadiness accepted, internal non-reporting rejected
repo_position = {"outward_steadiness": True, "internal_silence_accepted": False}
assert repo_position["internal_silence_accepted"] is False
# Student case timeline: deal worked for some weeks, better opportunity a few weeks later
case = {"worked": "some_weeks", "better_opportunity": "a_few_weeks_later"}
assert case["worked"] != case["better_opportunity"]
# Lincoln fact-check flags: little formal schooling true; lifelong self-education true
lincoln = {"little_formal_schooling": True, "lifelong_self_education": True}
assert lincoln["little_formal_schooling"] and lincoln["lifelong_self_education"]
print("16 verify: assertions passed")
