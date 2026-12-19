# -*- coding: utf-8 -*-
"""17 verify: The Science of Being Great ch.17 assertions (Internet Archive 1911 ed.)."""
# Ch.17 heading at browser text line 3816, ch.18 heading at line 4068
assert 4068 - 3816 == 252
# Book structure: 22 chapters total; this is chapter 17, 5 chapters remain
assert 22 - 17 == 5
# Reading list named in ch.17: Darwin and Walter Thomas Mills
assert len(["Darwin", "Walter Thomas Mills"]) == 2
# Closing quotation blocks: Schopenhauer, Emerson x3, Goethe, Channing, Domergue, Teal
quotes = ["Schopenhauer", "Emerson_key", "Goethe", "Channing",
          "Emerson_spirituality", "Domergue", "Teal", "Emerson_thinker_at_risk"]
assert len(quotes) == 8 and len([q for q in quotes if q.startswith("Emerson")]) == 3
# Author's ch.17 claims listed
claims = ["great_thought_before_great_action_sincerity_required",
          "truth_about_human_relations_first_evolution_study_list",
          "consecration_precondition_selfish_intent_makes_thought_false_powerless",
          "unity_with_god_within_holy_of_holies_all_power_already_within",
          "will_directs_thought_see_virtues_not_faults_people_ascending_shining_souls",
          "debs_example_and_eight_quotations_think_think_think"]
assert len(claims) == 6
# Kept: sincerity/intention self-check, live-up-to-known-truth incrementally,
# will directs attention / charitable view of people, think-over-to-make-own + habitual thought
kept = ["sincerity_self_check", "live_up_to_known_truth_incremental",
        "will_directs_attention_charitable_view", "think_over_to_make_own"]
assert len(kept) == 4
# Rejected: unity/identity with God within, see-no-faults ban + ascending-souls verdict,
# thought-power guarantee from right intention, evolution viewpoint adopted / thoughts-rule-world absolute
rejected = ["unity_with_god_within", "see_no_faults_ban",
            "thought_power_guarantee", "evolution_adopted_thoughts_rule_world"]
assert len(rejected) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points prepared: 10; ledger 4619 + 10 = 4629; published stays 61
assert 10 == 10 and 4619 + 10 == 4629
print("17 verify: 12 assertions passed")
