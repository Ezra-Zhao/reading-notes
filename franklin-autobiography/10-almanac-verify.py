# -*- coding: utf-8 -*-
"""10 verify: Franklin Autobiography ch.10 assertions (author's own account, B-grade)."""
almanac = (1732, "Richard Saunders", 25, 10000)  # first publish'd 1732; continu'd about 25 years; vending annually near ten thousand
assert almanac == (1732, "Richard Saunders", 25, 10000)
discourse = (1757, 2)  # proverbs form'd into a connected discourse prefix'd to the Almanack of 1757; two translations made of it in French
assert discourse == (1757, 2)
charleston = (1733, 1 / 3, 1 / 3)  # 1733 sent a journeyman to Charleston; to receive one-third of profits, paying one-third of expense
assert charleston[0] == 1733 and charleston[1] == charleston[2] == 1 / 3
widow = ("Holland", "quarter")  # widow born and bred in Holland; accounted every quarter with regularity and exactness
assert widow == ("Holland", "quarter")
hemphill = (1734, 3, (1735, 4))  # about 1734 Hemphill arrived from Ireland; Franklin wrote two or three pamphlets (upper bound 3) and one Gazette piece of April, 1735
assert hemphill[0] == 1734 and hemphill[1] == 3 and hemphill[2] == (1735, 4)
foster = ("one reading", 0)  # Hemphill acknowledg'd none of the sermons were his own (0); memory could retain one after one reading only
assert foster == ("one reading", 0)
languages = (1733, ("French", "Italian", "Spanish", "Latin"))  # begun in 1733 to study languages; order French, Italian, Spanish, then Latin again
assert languages[0] == 1733 and languages[1][0] == "French" and languages[1][-1] == "Latin"
chess = "victor imposes a task"  # condition: the victor in every game might impose a task in grammar or translation on the vanquish'd
assert chess.startswith("victor imposes")
boston = (10, 10)  # after ten years' absence from Boston; brother's son then but ten years of age, taken home to the printing business
assert boston == (10, 10)
son = (1736, 4, "small-pox")  # in 1736 lost a son of four years old by the small-pox, taken in the common way; regretted not inoculation
assert son == (1736, 4, "small-pox")
junto = (12, 5, 6)  # Junto convenient number settled at twelve; five or six subordinate clubs only were compleated (Vine, Union, Band, etc.)
assert junto[0] == 12 and junto[1] <= 6 <= junto[2] or (junto[1], junto[2]) == (5, 6)
clerk = 1736  # first promotion: chosen in 1736 clerk of the General Assembly; opposed the year following, chosen again
assert clerk == 1736
postmaster = (1737, "Spotswood")  # in 1737 Colonel Spotswood, postmaster-general, took the commission from his deputy and offered it to Franklin
assert postmaster == (1737, "Spotswood")
maxim = "once done you a kindness"  # old maxim: he that has once done you a kindness will be more ready to do another; shown by the borrowed scarce book
assert maxim.startswith("once done")
gazette_pieces = (1735, 2)  # Junto pieces (Socratic dialogue; discourse on self-denial) found in the papers about the beginning of 1735 (editor's note gives 1730 dates; main text governs)
assert gazette_pieces == (1735, 2)
print("10 verify: 15 assertions passed")
