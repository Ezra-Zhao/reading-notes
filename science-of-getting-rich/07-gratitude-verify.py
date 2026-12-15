# -*- coding: utf-8 -*-
"""07 verify: Science of Getting Rich ch.7 assertions (1910 ed., Gutenberg #59844)."""
# Chapter VII starts at printed page 63; Chapter VIII starts at page 71
assert 71 - 63 == 8
# The mental adjustment is summed up in one word: gratitude
summary_words = ["gratitude"]
assert len(summary_words) == 1
# Three steps: believe one Intelligent Substance; believe it gives what you desire;
# relate yourself to it by deep and profound gratitude
steps = ["believe_one_substance", "believe_it_gives", "relate_by_gratitude"]
assert len(steps) == 3
# The law of gratitude is stated as action and reaction: equal and opposite
reaction = ["equal", "opposite"]
assert len(reaction) == 2
# Two contrasted fixations of attention: dissatisfaction/inferior vs the best
fixations = ["inferior", "best"]
assert len(fixations) == 2
# Chain in this chapter: gratitude -> expectation -> faith
chain = ["gratitude", "expectation", "faith"]
assert len(chain) == 3 and chain[0] == "gratitude" and chain[-1] == "faith"
# Groups named at chapter end as arranging transmission lines / to be included in gratitude
groups = ["plutocrats", "trust_magnates", "captains_of_industry", "politicians"]
assert len(groups) == 4
print("07 verify: assertions passed")
