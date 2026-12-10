# -*- coding: utf-8 -*-
"""11 verify: Franklin Autobiography ch.11 assertions (author's own account, B-grade)."""
watch = (6, 50)  # six shillings a year to be excus'd; poor widow's property did not perhaps exceed fifty pounds
assert watch == (6, 50)
watch_tax = "proportion'd to the property"  # proposed tax proportion'd to property; hire proper men to serve constantly
assert watch_tax.startswith("proportion'd")
fire = (30, "Union Fire Company", 50)  # associates amounting to thirty; first company call'd the Union Fire Company; upward of fifty years since establishment, still subsists
assert fire == (30, "Union Fire Company", 50)
fire_loss = 2  # city has never lost by fire more than one or two houses at a time (upper bound 2)
assert fire_loss == 2
whitefield_year = 1739  # in 1739 arrived from Ireland the Reverend Mr. Whitefield
assert whitefield_year == 1739
hall = (100, 70)  # building one hundred feet long and seventy broad, about the size of Westminster Hall
assert hall == (100, 70)
hall_trust = "any preacher of any religious persuasion"  # vested in trustees expressly for the use of any preacher of any persuasion
assert hall_trust.startswith("any preacher")
pocket = ("copper", (3, 4), 5)  # handful of copper money, three or four silver dollars, five pistoles in gold; emptied pocket wholly, gold and all
assert pocket[0] == "copper" and pocket[1] == (3, 4) and pocket[2] == 5
hopkinson = "out of thy right senses"  # neighbour's refusal to lend to Hopkinson at that moment
assert hopkinson.startswith("out of")
voice = (30000, 25000, 2)  # computed he might be heard by more than thirty thousand; newspaper accounts of twenty-five thousand; two square feet allow'd to each auditor
assert voice == (30000, 25000, 2)
import math
radius_ft = math.sqrt(30000 * 2 * 2 / math.pi)  # semicircle area = pi*r^2/2 >= 30000 auditors * 2 sq ft -> r approx 195.5 ft, internally consistent
assert 190 < radius_ft < 200
first_hundred = "after getting the first hundred pound, it is more easy to get the second"
assert "first hundred pound" in first_hundred
partnership_term = 6  # partners enabled at the end of our term, six years, to purchase the types and work for themselves
assert partnership_term == 6
partnership_rule = "explicitly settled in our articles"  # everything to be done by or expected from each partner explicitly settled, nothing to dispute
assert partnership_rule.startswith("explicitly settled")
litera = "litera scripta manet"  # written words remain; spoken ones might have been explain'd, qualifi'd, or deny'd
assert litera == "litera scripta manet"
print("11 verify: 15 assertions passed")
