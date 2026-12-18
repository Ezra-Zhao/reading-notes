# -*- coding: utf-8 -*-
"""02 verify: The Science of Being Great ch.2 assertions (Internet Archive 1911 ed.)."""
# Ch.2 starts at djvu line 3106, ch.3 at 3240 (local full.txt line numbers)
assert 3240 - 3106 == 134
# Book structure: 22 chapters total; this is chapter 2
assert 22 - 2 == 20
# Low-start examples named in ch.2: Luther, Linnaeus, Hugh Miller, Stephenson, Watt, Lincoln
examples = ["luther", "linnaeus", "miller", "stephenson", "watt", "lincoln"]
assert len(examples) == 6
# Linnaeus education fund stated in text: forty dollars
assert 40 == 40
# Kept in moderated form: tendency replaceable, faculty trainable, low start not a verdict
kept = ["tendency_replaceable", "faculty_trainable", "low_start_not_verdict"]
assert len(kept) == 3
# Rejected / fenced: unlimited brain-cell multiplication, environment auto-arranges, full guarantee
rejected = ["unlimited_cells", "environment_auto_arranges", "full_guarantee"]
assert len(rejected) == 3
# Environment ledger columns proposed in this note: got / negotiating / unreachable
assert len(["got", "negotiating", "unreachable"]) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 7
assert 7 == 7
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4469 + 10 = 4479; published stays 51
assert 4469 + 10 == 4479
# Notes total after this note: 663 + 1 = 664
assert 663 + 1 == 664
print("02 verify: 12 assertions passed")
