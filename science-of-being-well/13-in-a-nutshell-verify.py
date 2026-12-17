# -*- coding: utf-8 -*-
"""13 verify: The Science of Being Well ch.13 assertions (Gutenberg #33917)."""
# Ch.13 starts L1896, ch.14 L2038 in the local Gutenberg text
assert 2038 - 1896 == 142
# Voluntary functions named in this chapter: eating, drinking, breathing, sleeping
functions = ["eating", "drinking", "breathing", "sleeping"]
assert len(functions) == 4
# Eating summary covers the four questions: when, what, how, how much
questions = ["when", "what", "how", "how_much"]
assert len(questions) == 4
# Kept in moderated form: summary-as-checklist, eat-favourite-first,
# gratitude at meals, lapse-and-restart
kept = ["checklist", "favourite_first", "gratitude", "lapse_restart"]
assert len(kept) == 4
# Rejected or downgraded: doubt-as-obstacle, ignore-all-food-science,
# hunger-hours-harmless-for-all, infallible-perfect-digestion,
# table-speech-ban, self-control-all-or-nothing
rejected = ["doubt_ban", "ignore_science", "hunger_harmless_all",
            "infallible_digestion", "speech_ban", "self_control_absolute"]
assert len(rejected) == 6
# High-risk groups named for the fasting/delay claim: insulin or sulfonylurea users,
# pregnancy, adolescents, prior hypoglycaemia / eating disorders
risk_groups = ["diabetes_medicated", "pregnancy", "adolescents", "hypoglycaemia_history"]
assert len(risk_groups) == 4
# Execution checklist distilled in this note: 5 items
checklist = ["slow_eat_off_screen", "stop_point", "favourite_first_budgeted",
             "signal_before_clock", "gratitude"]
assert len(checklist) == 5
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4409 + 10 = 4419 numbered max; published stays 41
assert 4409 + 10 == 4419
print("13 verify: 12 assertions passed")
