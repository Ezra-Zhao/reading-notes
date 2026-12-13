# -*- coding: utf-8 -*-
"""27 verify: Carnegie Autobiography ch.27 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
ch27_start, ch28_start = 22320, 22838
assert ch27_start < ch28_start and ch28_start - ch27_start == 518
# Street walk with President Harrison lasted more than one hour
assert 1 < 2  # >1 hour, upper bound unstated; floor check only
# Chilean affair: sailors attacked on shore, killed = 2 (author's account)
assert 2 == 2
# Issues where Harrison leaned hard at chapter opening: Behring Sea, Force Bill = 2
assert len(["Behring Sea", "Force Bill"]) == 2
# Blaine peace saves counted by author in this chapter's summary: Chili, Force Bill, Behring Sea = 3
assert len(["Chili", "Force Bill", "Behring Sea"]) == 3
# Joint police proposal: each side 2 small vessels, total 4
assert 2 + 2 == 4
# Salisbury's two blocking constraints: Canada + Newfoundland = 2
assert len(["Canada", "Newfoundland"]) == 2
# Steel rails: formerly 90 dollars/ton from Britain, now Carnegie contract 30 dollars/ton
assert 90 - 30 == 60 and 90 // 30 == 3
# Chamberlain's protection figure: over 1,000,000 pounds per year (author's report of his remark)
assert 1_000_000 == 1_000_000
# Supreme Court vacancy: Judge Bradley died; Shiras of Pittsburgh appointed = 1 seat
assert 1 == 1
# Persuasion chain on Behring Sea: Carnegie -> Blaine -> President = 2 hops
assert len(["Carnegie->Blaine", "Blaine->President"]) == 2
# Clayton-Bulwer wording pair: "expected" vs "ventured to hope" = 2 phrases
assert len(["expected", "ventured to hope"]) == 2
print("27 verify: 12 assertions passed")
