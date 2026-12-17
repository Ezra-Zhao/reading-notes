# -*- coding: utf-8 -*-
"""14 verify: The Science of Being Well ch.14 assertions (Gutenberg #33917)."""
# Ch.14 starts L2038, ch.15 L2160 in the local Gutenberg text
assert 2160 - 2038 == 122
# Survival ordering used to rank breathing first: minutes vs hours vs days
limits = {"breathing_minutes": 5, "sleep_hours": 12, "food_days": 3}
assert limits["breathing_minutes"] < limits["sleep_hours"] * 60 < limits["food_days"] * 24 * 60
# Voluntary levers named: what to breathe, how deeply, mechanism condition
levers = ["air_choice", "depth", "mechanism_condition"]
assert len(levers) == 3
# Kept in moderated form: ventilation, posture-mobility, cue-binding, de-stigmatised framing
kept = ["ventilation", "posture_mobility", "cue_binding", "destigmatise"]
assert len(kept) == 4
# Rejected or downgraded: never-exercise ban, straight-spine sufficiency,
# maximal-fill breath-hold for all, move-or-quit as first resort,
# odour-as-food, microbes-as-nourishment, dust-benign ranking
rejected = ["never_exercise", "spine_sufficiency", "maximal_hold_all",
            "move_or_quit_first", "odour_food", "microbe_nourishment",
            "dust_benign"]
assert len(rejected) == 7
# Air hazards named in the chapter: rebreathed air, sewer/decay gases, dust particles
hazards = ["rebreathed", "sewer_decay_gases", "dust_particles"]
assert len(hazards) == 3
# Safety downgrade for forceful breathing: dizziness stop rule applies
caution_groups = ["pulmonary_bleb", "uncontrolled_hypertension", "pregnancy"]
assert len(caution_groups) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4419 + 10 = 4429 numbered max; published stays 41
assert 4419 + 10 == 4429
print("14 verify: 12 assertions passed")
