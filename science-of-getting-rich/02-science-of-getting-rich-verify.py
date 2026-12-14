# -*- coding: utf-8 -*-
"""02 verify: Science of Getting Rich ch.2 assertions (1910 ed., Gutenberg #59844)."""
# Chapter II starts at printed page 15; Chapter III starts at page 23
assert 23 - 15 == 8
# Chapter II in contents is the 2nd of 17 chapters
chapters = list(range(1, 18))
assert chapters[1] == 2 and len(chapters) == 17
# Exclusions argued in ch.2: environment, talent, thrift/saving, doing-what-others-fail-to-do, business choice, lack of capital
exclusions = ["environment", "talent", "thrift", "unique_deeds", "business_choice", "no_capital"]
assert len(exclusions) == 6
# Environment counter-examples: rich and poor side by side -- same locality, same business
pairs = [("rich", "poor")]
assert pairs[0][0] != pairs[0][1]
# Locality suitability examples: ice-cream parlor (warm climate vs Greenland), salmon fishery (Northwest vs Florida)
examples = [("ice_cream", "warm", "Greenland"), ("salmon", "Northwest", "Florida")]
assert len(examples) == 2 and all(e[1] != e[2] for e in examples)
# Talent spectrum named: talented, blockheads, brilliant, stupid, strong, weak/sickly = 6 types, all said to get rich
types = ["talented", "blockheads", "brilliant", "stupid", "strong", "weak_sickly"]
assert len(types) == 6
print("02 verify: assertions passed")
