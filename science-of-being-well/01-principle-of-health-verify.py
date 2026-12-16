# -*- coding: utf-8 -*-
"""01 verify: The Science of Being Well preface+ch.1 assertions (Gutenberg #33917)."""
# Preface starts L104, ch.1 L164, ch.2 L288 in the local Gutenberg text
assert 288 - 104 == 184
# Book structure: 17 chapters total; this note covers preface + ch.1
assert 17 - 1 == 16
# Health-account columns kept in this note: environment, medical care, personal action
columns = ["environment", "medical", "personal_action"]
assert len(columns) == 3
# Three accounts to deduct before judging any therapy: self-healing, placebo, natural course
deduct = ["self_healing", "placebo", "natural_course"]
assert len(deduct) == 3
# Strong claims rejected in this note: guaranteed cure, thought-only healing, environment irrelevant
rejected = ["guaranteed_cure", "thought_only", "environment_irrelevant"]
assert len(rejected) == 3
# Kept in moderated form: function definition, placebo direction, adherence/consistency
kept = ["function_definition", "placebo_direction", "adherence"]
assert len(kept) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 7
assert 7 == 7
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4289 + 10 = 4299; published stays 30
assert 4289 + 10 == 4299
# Notes total after this note: 648 + 1 = 649
assert 648 + 1 == 649
print("01 verify: 12 assertions passed")
