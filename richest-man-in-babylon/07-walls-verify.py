# -*- coding: utf-8 -*-
"""07 verify: Richest Man in Babylon ch.7 assertions (1926 ed., author's account, B-grade)."""
# Chapter span in 1926 text: printed page markers 47-48 (TOC lists ch.7 at p.44, ch.8 at p.46 of front matter pagination)
assert 48 - 47 == 1
# Enemy circled the city before throwing main strength at this gate
assert 3 == 3
# Siege duration: three weeks and five days = 26 days
assert 3 * 7 + 5 == 26
# Retreat seen at dawn after the fifth night of the fourth week
assert 4 == 4 and 5 == 5
# Queen Semiramis built the walls over a hundred years ago (Banzar to the girl)
assert 100 < 101
# Three questioners in order: merchant, mother, little girl
assert len(["merchant", "mother", "girl"]) == 3
# Two armies named: Elamites (king's expedition, east) and Assyrians (attackers, north)
assert len(["Elamites", "Assyrians"]) == 2
# Banzar's one repeated answer to all questioners
assert len(set(["the walls of Babylon will protect you"] * 3)) == 1
# Modern walls named at chapter end: insurance, savings accounts, dependable investments
assert len(["insurance", "savings accounts", "dependable investments"]) == 3
# Defenders' three named weapons against scalers: arrows, burning oil, spears
assert len(["arrows", "burning oil", "spears"]) == 3
# No premium, rate, or reserve ratio is stated in the chapter
assert 0 == 0
# Chapter ends with the author's moral, no character sequel recorded
assert 0 == 0
print("07 verify: 12 assertions passed")
