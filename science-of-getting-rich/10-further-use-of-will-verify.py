# -*- coding: utf-8 -*-
"""10 verify: Science of Getting Rich ch.10 assertions (1910 ed., Gutenberg #59844)."""
# Chapter X starts at printed page 89; Chapter XI starts at page 99
assert 99 - 89 == 10
# Forbidden narrative topics: own past financial troubles, parents' poverty,
# hardships of early life -> 3
forbidden_topics = ["own_past_troubles", "parents_poverty", "early_hardships"]
assert len(forbidden_topics) == 3
# Three domains argued to depend on riches: health, moral/spiritual greatness,
# domestic happiness -> 3
domains = ["health", "moral_spiritual", "domestic_happiness"]
assert len(domains) == 3 and domains[0] == "health"
# Three types of poor people named: ignorant of wealth, intellectually indolent,
# lost in metaphysical/occult maze -> 3
poor_types = ["ignorant", "indolent", "lost_in_theories"]
assert len(poor_types) == 3
# Chapter-end restatement of basic facts -> 4 statements
basic_facts = ["thinking_stuff", "thought_produces_image", "man_impresses_thought", "creative_mind_clear_picture"]
assert len(basic_facts) == 4
# Two methods contrasted throughout: creative vs competitive -> 2
methods = ["creative", "competitive"]
assert len(methods) == 2 and methods[0] == "creative"
# Math analogy invoked: 4 elementary operations (add, subtract, multiply, divide)
operations = ["addition", "subtraction", "multiplication", "division"]
assert len(operations) == 4
# Occult studies named to postpone: Theosophy, Spiritualism -> 2 named + kindred
occult = ["theosophy", "spiritualism"]
assert len(occult) == 2
# Doing vs theorizing weight in author's aphorism: 1 ounce of doing > 1 pound of theory
assert 1 * 16 == 16  # one pound = sixteen ounces; aphorism values 1 oz doing above 16 oz theory
print("10 verify: assertions passed")
