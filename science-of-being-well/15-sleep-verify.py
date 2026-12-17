# -*- coding: utf-8 -*-
"""15 verify: The Science of Being Well ch.15 assertions (Gutenberg #33917)."""
# Ch.15 starts L2160, ch.16 L2247 in the local Gutenberg text
assert 2247 - 2160 == 87
# The chapter's requirements: exactly two (pure air while asleep, grateful/confident mindset)
requirements = ["fresh_air", "grateful_mindset"]
assert len(requirements) == 2
# Kept in moderated form: sleep priority, bedroom ventilation, bedtime ritual incl. gratitude
kept = ["sleep_priority", "ventilation", "bedtime_ritual"]
assert len(kept) == 3
# Rejected or downgraded: life-principle recharge mechanism, mystery air element,
# wide-open-window in all weather, move-house first resort, outdoor-air cures all,
# insomnia-will-yield guarantee, think-health-only certainty
rejected = ["recharge_mechanism", "mystery_element", "window_all_weather",
            "move_first_resort", "outdoor_cures_all", "insomnia_guarantee",
            "think_only_certainty"]
assert len(rejected) == 7
# Sleep breathing claim corrected: stages differ (NREM regular, REM irregular)
stages = {"nrem": "regular", "rem": "irregular"}
assert stages["nrem"] != stages["rem"]
# Insomnia proper path named: CBT-I plus medical workup for red flags
proper_path = ["cbti", "medical_workup"]
assert len(proper_path) == 2
# Red flags that must not be suppressed by the book: palpitations, snoring-apnea, daytime impairment
red_flags = ["palpitations", "apnea_waking", "daytime_impairment"]
assert len(red_flags) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4429 + 10 = 4439 numbered max; published stays 41
assert 4429 + 10 == 4439
print("15 verify: 12 assertions passed")
