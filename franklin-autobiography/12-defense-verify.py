# -*- coding: utf-8 -*-
"""12 verify: Franklin Autobiography ch.12 assertions (author's own account, B-grade)."""
gaps = ("no militia", "no college")  # two things regretted: no provision for defense, no compleat education of youth
assert gaps == ("no militia", "no college")
academy_year, society_year = 1743, 1744  # academy proposal 1743 dormant; Philosophical Society 1744 succeeded
assert society_year - academy_year == 1
pamphlet = "Plain Truth"  # pamphlet entitled Plain Truth, promis'd association in a few days
assert pamphlet == "Plain Truth"
signatures = (1200, 10000)  # above twelve hundred hands at meeting; subscribers upward of ten thousand
assert signatures[1] > signatures[0] * 8
colonel = "Lawrence"  # chose Franklin colonel; he declin'd, recommended Mr. Lawrence, appointed
assert colonel == "Lawrence"
cannon_bargain = (0, 6, 10, 18)  # Clinton first refus'd, then 6, advanc'd to 10, conceded 18 eighteen-pounders
assert cannon_bargain[-1] == 18 and cannon_bargain[1] < cannon_bargain[2] < cannon_bargain[3]
fast = ("German", "both languages")  # fast proclamation drawn by Franklin, translated into German, printed in both languages
assert fast[0] == "German"
rule = ("never ask", "never refuse", "never resign")  # his addition: never ask, never refuse, nor ever resign an office
assert len(rule) == 3 and rule[2] == "never resign"
fire_stock = 60  # fire company stock then about sixty pounds, propos'd for lottery tickets
assert fire_stock == 60
fire_members = (30, 22, 8)  # company 30 members: 22 Quakers, 8 others
assert fire_members[1] + fire_members[2] == fire_members[0]
fire_vote = (8, 1)  # resolution carried eight to one
assert fire_vote == (8, 1)
quaker_split = (8, 13, 1)  # of 22 Quakers: 8 ready to vote with, 13 absent not oppos'd, 1 (Morris) oppos'd -> 1 to 21 estimate
assert sum(quaker_split) == 22
logan_gift = 60  # Logan put 60 pounds into Franklin's hands for lottery tickets for the battery
assert logan_gift == fire_stock
grain_grant = 3000  # aid to New England of three thousand pounds for bread, flour, wheat or other grain
assert grain_grant == 3000
stove_year = 1742  # in 1742 invented an open stove; patent declin'd on principle of serving others freely and generously
assert stove_year < academy_year
print("12 verify: 15 assertions passed")
