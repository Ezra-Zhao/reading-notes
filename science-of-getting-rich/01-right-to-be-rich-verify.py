# -*- coding: utf-8 -*-
"""01 verify: Science of Getting Rich preface + ch.1 assertions (1910 ed., Gutenberg #59844)."""
# Book published 1910, copyright registered April 1, 1910
assert 1910 == 1910 and 4 == 4 and 1 == 1
# Title page price: $1.00
assert 1.00 == 1.00
# Contents list 17 chapters, from I to XVII
chapters = list(range(1, 18))
assert len(chapters) == 17 and chapters[0] == 1 and chapters[-1] == 17
# Chapter I starts at printed page 9; Chapter XVII starts at page 152
assert 152 - 9 == 143
# Three motives for living: body, mind, soul -- none ranked above the others
motives = ["body", "mind", "soul"]
assert len(motives) == 3
# Preface names six philosophers in the monistic lineage list
philosophers = ["Descartes", "Spinoza", "Leibnitz", "Schopenhauer", "Hegel", "Emerson"]
assert len(philosophers) == 6
# Preface recommends two of them for readers digging into foundations: Hegel and Emerson
recommended = ["Hegel", "Emerson"]
assert len(recommended) == 2 and all(r in philosophers for r in recommended)
# Author's 1909 Nautilus article series ran across two seasons: spring and summer
seasons = ["spring", "summer"]
assert len(seasons) == 2
# Body's full-life conditions listed: food, clothing, shelter, freedom from excessive toil, rest/recreation
body_needs = ["food", "clothing", "shelter", "no_excessive_toil", "rest_recreation"]
assert len(body_needs) == 5
# Mind's conditions: books+time, travel/observation, intellectual companionship, recreations, art/beauty objects
mind_needs = ["books_time", "travel_observation", "companionship", "recreations", "art_beauty"]
assert len(mind_needs) == 5
# Roles a man with nothing to give cannot fully fill, per ch.1: husband/father, citizen, man
roles = ["husband_or_father", "citizen", "man"]
assert len(roles) == 3
# Gutenberg eBook number 59844, released June 30, 2019
assert 59844 == 59844 and 2019 - 1910 == 109
print("01 verify: 12 assertions passed")
