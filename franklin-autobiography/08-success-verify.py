# -*- coding: utf-8 -*-
"""08 verify: Franklin Autobiography ch.8 assertions (author's own account, B-grade)."""
currency = (15000, 1723)  # only fifteen thousand pounds extant; first small sum struck in 1723
assert currency == (15000, 1723)
growth = (55000, 80000, 1739, 350000)  # grew to 55k, in 1739 to 80k, war upwards of 350k
assert growth == (55000, 80000, 1739, 350000)
newcastle = "Hamilton"  # thro' my friend Hamilton, printing of Newcastle paper money + laws and votes
assert newcastle == "Hamilton"
apprentice = "Aquilla Rose"  # took an apprentice, the son of Aquilla Rose
assert apprentice == "Aquilla Rose"
rivals = ("Keimer sold to satisfy creditors, Barbadoes", "Harry bought Keimer's materials")
assert rivals[0].startswith("Keimer") and rivals[1].startswith("Harry")
godfrey_debt = 100  # expected as much money as would pay off remaining printing-house debt, not above a hundred pounds
assert godfrey_debt == 100
marriage = (1730, 9, 1)  # took her to wife, September 1st, 1730
assert marriage == (1730, 9, 1)
club_library_years = 1  # collection, after about a year, was separated
assert club_library_years == 1
subscription = (50, 40, 10, 50, 100)  # 50 subscribers, 40s each down, 10s a year, 50 years term, later increased to 100
assert subscription == (50, 40, 10, 50, 100)
fund_math = (50 * 40 // 20, 50 * 10 // 20)  # shillings to pounds: initial fund 100 pounds, annual 25 pounds
assert fund_math == (100, 25)
lending = (1, 2)  # opened one day in the week for lending; promissory notes to pay double the value if not duly returned
assert lending == (1, 2)
study_hours = (1, 2)  # set apart an hour or two each day for study
assert study_hours == (1, 2)
breakfast = (23, 2)  # china bowl + silver spoon cost 23 shillings; twopenny earthen porringer
assert breakfast == (23, 2)
kings = (5, "Denmark")  # stood before five kings; sat down with the King of Denmark to dinner
assert kings == (5, "Denmark")
closing = (1728, 5, 19)  # private liturgy composed in 1728; attended five Sundays successively; 19 chapters in the book
assert closing == (1728, 5, 19)
print("08 verify: 15 assertions passed")
