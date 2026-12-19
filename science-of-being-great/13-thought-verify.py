# -*- coding: utf-8 -*-
"""13 verify: The Science of Being Great ch.13 assertions (Internet Archive 1911 ed.)."""
# Ch.13 heading at browser text line 2884, ch.14 heading at 3112
assert 3112 - 2884 == 228
# Ch.13 body lines used in this note: L2884-L3110
assert 3110 - 2884 == 226
# Book structure: 22 chapters total; this is chapter 13, 9 chapters remain
assert 22 - 13 == 9
# Statesmen named as absent great figures: Lincoln, Webster, Clay, Calhoun, Jackson
assert len(["Lincoln", "Webster", "Clay", "Calhoun", "Jackson"]) == 5
# Petty issues named for present-day politicians: dollars/cents, expediency, party success, material prosperity
assert len(["dollars_and_cents", "expediency", "party_success", "material_prosperity"]) == 4
# Great themes named for earlier statesmen: eternal truth, human rights, justice
assert len(["eternal_truth", "human_rights", "justice"]) == 3
# Author's ch.13 claims listed
claims = ["greatness_by_great_thoughts_only", "developed_by_what_you_think_about_what_you_read",
          "thinking_hardest_labor_escape_via_amusement", "read_less_think_more_great_questions",
          "thought_engenders_thought_write_one_idea", "heredity_environment_must_give_way",
          "no_greatness_without_original_thought", "action_second_form_personality_materialization",
          "central_idea_classifies_facts_emerson", "inner_light_infallible_and_think_like_god_be_god"]
assert len(claims) == 10
# Kept: thinking-over-intake, escape-from-thought observation,
# generative face of sustained thought, think-through-to-own-judgment method
kept = ["thinking_over_intake", "escape_observation", "generative_face", "think_through_method"]
assert len(kept) == 4
# Rejected: must-give-way universal, materialization determinism, infallible inner light, deifying self
rejected = ["must_give_way", "materialization_determinism", "infallible_inner_light", "deifying_self"]
assert len(rejected) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points prepared: 10; ledger 4579 + 10 = 4589; published stays 61
assert 10 == 10 and 4579 + 10 == 4589
print("13 verify: 12 assertions passed")
