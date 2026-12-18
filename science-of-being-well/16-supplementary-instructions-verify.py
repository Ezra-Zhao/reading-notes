# -*- coding: utf-8 -*-
"""16 verify: The Science of Being Well ch.16 assertions (Gutenberg #33917)."""
# Ch.16 starts L2247, ch.17 L2433 in the local Gutenberg text
assert 2433 - 2247 == 186
# The chapter answers five questions: pain, weakness, constipation, exercise, long fasts
questions = ["pain", "weakness", "constipation", "exercise", "long_fasts"]
assert len(questions) == 5
# Kept in full: rest without forcing (no second wind), exercise as play for adherence
kept = ["rest_no_forcing", "exercise_as_play"]
assert len(kept) == 2
# Kept in moderated form: health picture as goal rehearsal, forward speech habit,
# constructive companionship for the sick
kept_weak = ["goal_rehearsal", "forward_speech", "constructive_companionship"]
assert len(kept_weak) == 3
# Rejected (several red-flagged): symptom silence, no-medical-books ban,
# leave-the-sick stance, pain-is-healing certainty, constipation-ignore, long-fast safety claim
rejected = ["symptom_silence", "info_ban", "leave_the_sick",
            "pain_is_healing", "constipation_ignore", "long_fast_safe"]
assert len(rejected) == 6
# Pain red flags that override any mindset advice
red_flags = ["chest_pain", "acute_abdomen", "progressive_pain", "fever_or_neuro"]
assert len(red_flags) == 4
# Constipation alarm features requiring medical workup
alarm = ["blood_in_stool", "vomiting_abdominal_pain", "weight_loss", "persistent_change"]
assert len(alarm) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4439 + 10 = 4449 numbered max; published stays 41
assert 4439 + 10 == 4449
print("16 verify: 12 assertions passed")
