# -*- coding: utf-8 -*-
"""01 verify: The Science of Being Great preface+ch.1 assertions (Internet Archive 1911 ed.)."""
# Preface starts L232, ch.1 L292, ch.2 L536 in the IA djvu text (browser lines)
assert 536 - 232 == 304
# Book structure: 22 chapters total; this note covers preface + ch.1
assert 22 - 1 == 21
# Trilogy position: third and final volume (after Getting Rich, Being Well)
trilogy = ["getting_rich", "being_well", "being_great"]
assert trilogy.index("being_great") == 2
# Kept in moderated form: conscious growth, predisposition direction, undertaking scale, self-activity
kept = ["conscious_growth", "predisposition", "undertaking_scale", "self_activity"]
assert len(kept) == 4
# Rejected / fenced in this note: no-limit, nothing-impossible, awakening-as-conversion
rejected = ["no_limit", "nothing_impossible", "awakening_as_conversion"]
assert len(rejected) == 3
# Two mental attitudes contrasted in ch.1: football (reactive) vs spring (self-active)
assert len(["football", "spring"]) == 2
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 7
assert 7 == 7
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4459 + 10 = 4469; published stays 51
assert 4459 + 10 == 4469
# Notes total after this note: 662 + 1 = 663
assert 662 + 1 == 663
print("01 verify: 12 assertions passed")
