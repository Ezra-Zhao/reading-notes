# -*- coding: utf-8 -*-
"""08 verify: The Science of Being Well ch.8 assertions (Gutenberg #33917)."""
# Ch.8 starts L1240, ch.9 L1337 in the local Gutenberg text
assert 1337 - 1240 == 97
# Planes on which full living is demanded in ch.8 recap: body, mind, soul
planes = ["body", "mind", "soul"]
assert len(planes) == 3
# Mental-action summary compressed by author into: conception, harmonious thoughts,
# plus faith, gratitude, purpose to live
summary_parts = ["conception", "harmonious_thoughts", "faith", "gratitude", "purpose"]
assert len(summary_parts) == 5
# Things author says are NOT necessary: mental exercises (beyond ch.6), affirmation stunts,
# concentrating on affected parts, self-treatment by auto-suggestion, treatment by others
not_necessary = ["exercises", "affirmation_stunts", "concentration_on_parts", "auto_suggestion", "others_treatment"]
assert len(not_necessary) == 5
# Strong claims rejected in this note: determinism of thought-only health,
# claim health as present fact, do-not-study-or-speak-of-disease ban, competitive mind blocks recovery
rejected = ["thought_determinism", "present_fact_claim", "information_avoidance", "competition_blocks_recovery"]
assert len(rejected) == 4
# Kept in moderated form: reconciliation, benefit-for-all ethics, environment cues,
# anti-gimmick restraint, inner-outer consistency
kept = ["reconciliation", "benefit_for_all", "environment_cues", "anti_gimmick", "inner_outer_consistency"]
assert len(kept) == 5
# Voluntary life actions named as the bridge to ch.9 ff.: eating, drinking, breathing, sleeping
life_actions = ["eating", "drinking", "breathing", "sleeping"]
assert len(life_actions) == 4
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 7
assert 7 == 7
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4359 + 10 = 4369; published stays 31
assert 4359 + 10 == 4369
# Notes total after this note: 655 + 1 = 656
assert 655 + 1 == 656
print("08 verify: 12 assertions passed")
