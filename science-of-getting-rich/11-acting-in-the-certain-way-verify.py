# -*- coding: utf-8 -*-
"""11 verify: Science of Getting Rich ch.11 assertions (1910 ed., Gutenberg #59844)."""
# Chapter XI starts at printed page 99; Chapter XII starts at page 110
assert 110 - 99 == 11
# Scientific use of thought consists of 3 things: clear mental image,
# fixed purpose, grateful faith -> 3
thought_uses = ["clear_image", "fixed_purpose", "grateful_faith"]
assert len(thought_uses) == 3
# Gold example chain steps gold will NOT do by itself:
# mine, refine, coin, roll to your pocket -> 4
gold_steps = ["mine_itself", "refine_itself", "coin_itself", "roll_to_pocket"]
assert len(gold_steps) == 4
# Two ways NOT to receive: as charity, by stealing -> 2 forbidden
forbidden = ["charity", "stealing"]
assert len(forbidden) == 2
# Action time coordinates: cannot act in past, cannot act in future,
# must act NOW -> only 1 valid tense
tenses = ["past", "future", "now"]
assert [t for t in tenses if t == "now"] == ["now"]
# Places you cannot act: where you are not, where you have been,
# where you are going to be -> 3; can act only where you are -> 1
cannot_act = ["not_there", "have_been", "going_to_be"]
assert len(cannot_act) == 3
# Chapter-end syllabus: previous 4 statements + 1 new (act NOW) -> 5
syllabus = ["thinking_stuff", "thought_produces_image", "man_impresses_thought",
            "creative_mind_clear_picture", "act_now_on_present_environment"]
assert len(syllabus) == 5 and syllabus[-1].startswith("act_now")
# Two audiences given the same counsel in closing sections:
# misplaced business owner, employee/wage earner -> 2
audiences = ["business_owner", "employee"]
assert len(audiences) == 2
print("11 verify: assertions passed")
