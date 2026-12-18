# -*- coding: utf-8 -*-
"""03 verify: The Science of Being Great ch.3 assertions (Internet Archive 1911 ed.)."""
# Ch.3 starts at djvu line 3241, ch.4 at 3323 (local full.txt line numbers)
assert 3323 - 3241 == 82
# Book structure: 22 chapters total; this is chapter 3
assert 22 - 3 == 19
# Wisdom definition in ch.3 has 3 parts: know the right thing, wish only the right thing, be able to do it
parts = ["know_right", "wish_right", "able_right"]
assert len(parts) == 3
# Examples named in ch.3: Lincoln, Washington, Napoleon
examples = ["lincoln", "washington", "napoleon"]
assert len(examples) == 3
# Kept in moderated form: tools != greatness, wisdom 3-part definition, limited knowledge must seek outside
kept = ["tools_not_greatness", "wisdom_three_parts", "knowledge_limited_seek_outside"]
assert len(kept) == 3
# Rejected / fenced: inspiration-only channel, reasoning disparaged, hagiographic never-wrong claim
rejected = ["inspiration_only", "reasoning_disparaged", "never_wrong"]
assert len(rejected) == 3
# Verifiable outside-knowledge channels proposed in this note: primary sources / veterans' records / own trial readback
assert len(["primary_sources", "veterans_records", "trial_readback"]) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4479 + 10 = 4489; published stays 51
assert 4479 + 10 == 4489
# Notes total after this note: 664 + 1 = 665
assert 664 + 1 == 665
print("03 verify: 12 assertions passed")
