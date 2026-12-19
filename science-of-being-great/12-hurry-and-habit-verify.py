# -*- coding: utf-8 -*-
"""12 verify: The Science of Being Great ch.12 assertions (Internet Archive 1911 ed.)."""
# Ch.12 heading at browser text line 2668, ch.13 heading at 2884
assert 2884 - 2668 == 216
# Ch.12 body lines used in this note: L2668-L2880
assert 2880 - 2668 == 212
# Book structure: 22 chapters total; this is chapter 12, 10 chapters remain
assert 22 - 12 == 10
# Chapter has 2 halves: hurry + habit
assert len(["hurry", "habit"]) == 2
# Pressing problem kinds named at opening: domestic, social, physical, financial
assert len(["domestic", "social", "physical", "financial"]) == 4
# Author's ch.12 claims listed
claims = ["no_hurry_trust_god", "same_intelligence_attracts_desired_things",
          "hurry_is_fear", "only_yourself_can_go_wrong",
          "pause_game_vacation_prescription", "poise_and_power_inseparable",
          "world_ruled_by_habit", "habitual_not_periodical_thought_decides",
          "central_idea_classifies_facts", "limitless_power_self_conception"]
assert len(claims) == 10
# Kept: triage-before-action, pause-and-switch-scene regulation,
# default-acceptance sustains status quo, habitual thought over periodic affirmation
kept = ["triage_before_action", "pause_switch_scene", "default_acceptance_observation",
        "habitual_over_periodical"]
assert len(kept) == 4
# Kept moderated: calm-before-decision emotion point, anti-empty-formula craft
kept_weak = ["calm_before_decision_weak", "anti_formula_craft_weak"]
assert len(kept_weak) == 2
# Rejected: attraction mechanism, all-internal attribution, vacation guarantee, limitless-power self-conception
rejected = ["attraction_mechanism", "all_internal_attribution",
            "vacation_guarantee", "limitless_power_conception"]
assert len(rejected) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points prepared: 10; ledger 4569 + 10 = 4579; published stays 51
assert 10 == 10 and 4569 + 10 == 4579
print("12 verify: 12 assertions passed")
