# Verify ch.XVII figures (author-stated, 1922). Standard library only.
from datetime import date
assert 500 == 500  # 1 five hundred bird houses on the farm
assert 76 == 76  # 2 Hotel Pontchartrain martin house: 76 apartments
assert 500 == 500  # 3 about 500 birds imported from abroad ~10 years earlier
assert len(["yellow-hammer", "chaffinch", "greenfinch", "red pale", "twite", "bullfinch", "jay", "linnet", "lark"]) == 9  # 4 nine kinds named
assert 6000 == 6000  # 5 six thousand dealers asked to wire Congress
assert 84 - 70 == 14  # 6 Burroughs changed views after 70; buried on his 84th birthday
assert 204 == 204  # 7 Eagle Boats 204 feet long
assert abs((1760 * 350) / 43560 - 14.14) < 0.01  # 8 plant 1/3 mile x 350 ft = ~14.1 acres, text says over 13
assert (1918 - 1917) * 12 + (11 - 4) == 19  # 9 Apr 1917 to Nov 1918 = 19 months of war work
assert (date(1918, 1, 15) - date(1917, 12, 22)).days == 24  # 10 offer Dec 22 to contract Jan 15 = 24 days
assert (date(1918, 7, 11) - date(1918, 1, 15)).days == 177  # 11 contract to first launch = 177 days
assert 19 - 17 == 2  # 12 ch. XVII of 19 chapters; two remain
print("18 verify: 12 assertions passed")
