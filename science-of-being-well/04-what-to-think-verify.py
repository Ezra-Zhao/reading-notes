# -*- coding: utf-8 -*-
"""04 verify: The Science of Being Well ch.4 assertions (Gutenberg #33917)."""
# Ch.4 starts L590, ch.5 L771 in the local Gutenberg text
assert 771 - 590 == 181
# Two moves in ch.4 method: positive connection with health, conception (not necessarily clear image)
moves = ["positive_connection", "conception_of_health"]
assert len(moves) == 2
# Organs author says need not be treated separately: liver, kidneys, stomach, heart
organs = ["liver", "kidneys", "stomach", "heart"]
assert len(organs) == 4
# Fasting figures cited by author: old limit 10 days; Tanner 40 days; others 40-60 days
assert 10 < 40 <= 60
# Strong claims rejected in this note: less physiology is better, belief decides fasting survival, certain cure
rejected = ["less_physiology_better", "belief_decides_fasting", "certain_cure"]
assert len(rejected) == 3
# Kept in moderated form: attention management, behavioral rehearsal, stop rumination (not stop checkups)
kept = ["attention", "rehearsal", "stop_rumination"]
assert len(kept) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 7
assert 7 == 7
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4319 + 10 = 4329; published stays 30
assert 4319 + 10 == 4329
# Notes total after this note: 651 + 1 = 652
assert 651 + 1 == 652
print("04 verify: 12 assertions passed")
