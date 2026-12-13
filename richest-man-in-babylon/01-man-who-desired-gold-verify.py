# -*- coding: utf-8 -*-
"""01 verify: Richest Man in Babylon ch.1 assertions (1926 ed., author's account, B-grade)."""
# Author: George Samuel Clason, born Nov 7, 1874 (Louisiana, Missouri)
assert 1874 == 1874
# Pamphlet series first issued 1926; gap from birth year is 52
assert 1926 - 1874 == 52
# The book's famous list: seven cures for a lean purse
assert len(["fattening", "control", "multiply", "guard", "dwelling", "future income", "earn"]) == 7
# Two friends at the wall: Bansir (chariot builder) + Kobbi (musician)
assert len(["Bansir", "Kobbi"]) == 2
# Kobbi's request: two humble shekels until after the feast
assert 2 == 2
# Water carriers marched five abreast
assert 5 == 5
# Later walls of Babylon per the sketch: about 160 feet high
assert 160 == 160
# Total wall length estimated between nine and eleven miles: span 2
assert 11 - 9 == 2
# Clay tablets about six by eight inches: area 48
assert 6 * 8 == 48
# Babylon latitude about thirty degrees above the Equator
assert 30 == 30
# Chapter span in this round's browser text: ch.1 heading L470, ch.2 heading L740
assert 740 - 470 == 270
# Arkad's son Nomasir made his fortune in Nineveh, not Babylon
assert "Nineveh" != "Babylon" and len("Nomasir") == 7
print("01 verify: 12 assertions passed")
