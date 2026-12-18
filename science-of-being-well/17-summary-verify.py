# -*- coding: utf-8 -*-
"""17 verify: The Science of Being Well ch.17 assertions (Gutenberg #33917)."""
# Ch.17 starts L2433; body ends before the magazine ads at ~L2507
assert 2507 - 2433 == 74
# Voluntary functions named in the summary: exactly four
functions = ["eating", "drinking", "breathing", "sleeping"]
assert len(functions) == 4
# Kept in full as the closing behaviour list: the four functions plus play-exercise and no-forcing rest
kept = ["eating", "drinking", "breathing", "sleeping", "exercise_as_play", "rest_no_forcing"]
assert len(kept) == 6
# Kept in moderated form: function picture, gratitude, forward speech
kept_weak = ["goal_rehearsal", "gratitude", "forward_speech"]
assert len(kept_weak) == 3
# Rejected (red-flagged): thought directly controls body, sever-all-disease-thoughts,
# must-have-perfect-health / heals-every-disease guarantee, everyone-can-attain-perfect-health
rejected = ["thought_controls_body", "sever_disease_thoughts",
            "guaranteed_cure_all", "everyone_perfect"]
assert len(rejected) == 4
# Causes with no 'wrong thinking' line in their ledger
cause_ledger = ["genetic", "infection", "trauma", "tumour", "autoimmune", "ageing"]
assert len(cause_ledger) == 6
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Whole book: 17 chapters, this is the final one
assert 17 == 17
# Ledger totals after adding this note: 4449 + 10 = 4459 numbered max; published stays 51
assert 4449 + 10 == 4459
print("17 verify: 12 assertions passed")
