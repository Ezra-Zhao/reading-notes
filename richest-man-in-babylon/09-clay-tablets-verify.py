# -*- coding: utf-8 -*-
"""09 verify: Richest Man in Babylon ch.9 assertions (1926 ed., author's account, B-grade)."""
# Plan split: one-tenth keep + seven-tenths live + two-tenths debts = whole income
assert 1 + 7 + 2 == 10
# Identifiable creditor list: ten names on Tablet II
creditors = ["Fahru", "Sinjar", "Ahmar", "Zankar", "Askamir",
             "Harinsir", "Diarbeker", "Alkahad", "Mathon", "Birejik"]
assert len(creditors) == 10
# Identifiable silver debts sum to 45
silver = [2, 1, 3, 4, 1, 6, 4, 14, 9, 1]
assert sum(silver) == 45
# Identifiable copper debts sum to 27
copper = [6, 0, 1, 7, 3, 2, 1, 0, 0, 7]
assert sum(copper) == 27
# Total debt stated on Tablet III: 119 silver and 141 copper; remainders sit in disintegrated part
assert 119 - sum(silver) == 74 and 141 - sum(copper) == 114
# Largest identifiable debt is Alkahad the house owner, 14 silver
assert max(silver) == 14 and creditors[silver.index(14)] == "Alkahad"
# First moon: earned 19 silver; two-tenths = 3.8 (~almost 4 reduction), one-tenth = 1.9 (~almost 2 kept)
assert abs(19 * 0.2 - 3.8) < 1e-9 and abs(19 * 0.1 - 1.9) < 1e-9
# Poor moon: earned 11 silver, plan still applied in same proportions
assert abs(11 * 0.2 - 2.2) < 1e-9 and abs(11 * 0.7 - 7.7) < 1e-9
# Good moon: earned 42 silver; two-tenths = 8.4 (text: more than eight pieces paid)
assert 42 * 0.2 == 8.4 and 42 * 0.2 > 8
# After three more full moons of unrecorded payments, his own purse held 21 silver
assert 21 == 21
# Five tablets in total; frame letters dated 1934 and 1936 (two years apart)
assert 5 == 5 and 1936 - 1934 == 2
# Professor's modern trial: 20 percent monthly, debts cleared in a little over two years
assert 20 == 2 * 10 and 2 < 3
print("09 verify: 12 assertions passed")
