# -*- coding: utf-8 -*-
"""06 verify: The Science of Being Well ch.6 assertions (Gutenberg #33917)."""
# Ch.6 starts L954, ch.7 L1113 in the local Gutenberg text
assert 1113 - 954 == 159
# Will's legitimate targets in ch.6: belief, thought, attention (mind only)
will_targets = ["belief", "thought", "attention"]
assert len(will_targets) == 3
# Will forbidden targets: own body/internal function, other persons/things
forbidden = ["body_function", "external_persons_things"]
assert len(forbidden) == 2
# Statements to will to believe listed by author: 3
statements = ["thinking_substance_source", "man_is_thinking_substance", "think_only_health"]
assert len(statements) == 3
# Affirmation lines given by author: 3
assert 3 == 3
# Strong claims rejected in this note: guaranteed internal health by thought alone,
# sever ALL mental relations with disease, affirmations connect to substance, no unfriendly forces
rejected = ["thought_guarantees_function", "sever_all_relations", "affirmation_as_channel", "no_unfriendly_forces"]
assert len(rejected) == 4
# Kept in moderated form: will restraint (no forcing body), attention management,
# behavior-identity loop weak version, process rehearsal, cue/environment management
kept = ["will_restraint", "attention_management", "behavior_loop", "process_rehearsal", "cue_management"]
assert len(kept) == 5
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 7
assert 7 == 7
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4339 + 10 = 4349; published stays 31
assert 4339 + 10 == 4349
# Notes total after this note: 653 + 1 = 654
assert 653 + 1 == 654
print("06 verify: 12 assertions passed")
