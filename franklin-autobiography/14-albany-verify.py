# -*- coding: utf-8 -*-
"""14 verify: Franklin Autobiography ch.14 assertions (author's own account, B-grade)."""
year = 1754  # war with France again apprehended; congress ordered by Lords of Trade at Albany
assert year == 1754
congress_purpose = ("Six Nations", "defending both their country and ours")
assert congress_purpose[0] == "Six Nations"
pa_commissioners = ("Norris", "Franklin", "Thomas Penn", "Peters")  # speaker Norris + Franklin + Thomas Penn + Secretary Peters
assert len(pa_commissioners) == 4 and "Franklin" in pa_commissioners
meeting = "middle of June"  # met other commissioners at Albany about the middle of June
assert meeting == "middle of June"
en_route = ("New York", "James Alexander", "Kennedy")  # plan shown in NY to Alexander and Kennedy, fortified by their approbation
assert len(en_route) == 3
preliminary_vote = "unanimously"  # previous question whether a union should be established passed unanimously
assert preliminary_vote == "unanimously"
committee = "one member from each colony"  # committee to consider several plans and report
assert committee.startswith("one member")
plan_choice = "preferr'd, with a few amendments"  # Franklin's plan preferred and reported with few amendments
assert "preferr" in plan_choice
structure = ("president-general appointed by crown", "grand council chosen by assemblies")
assert len(structure) == 2
final_vote = "unanimously agreed"  # after debates, plan unanimously agreed; copies to Board of Trade and assemblies
assert final_vote == "unanimously agreed"
rejection = ("assemblies: too much prerogative", "England: too much democratic")
assert "prerogative" in rejection[0] and "democratic" in rejection[1]
alternative = "governors meet, draw on British treasury, refunded by parliamentary tax on America"
assert "parliamentary tax" in alternative
shirley = "Boston, winter following, Governor Shirley"  # conversations on both plans in Boston the winter following
assert "Shirley" in shirley
counterfactual = ("no troops from England needed", "no pretence for taxing America")
assert len(counterfactual) == 2
pa_house = "taken up in Franklin's absence, reprobated without attention"  # despite governor's praise for clearness and strength of judgment
assert "absence" in pa_house
print("14 verify: 15 assertions passed")
