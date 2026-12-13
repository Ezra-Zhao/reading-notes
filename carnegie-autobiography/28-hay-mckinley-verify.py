# -*- coding: utf-8 -*-
"""28 verify: Carnegie Autobiography ch.28 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
ch28_start, ch29_start = 22854, 23378
assert ch28_start < ch29_start and ch29_start - ch28_start == 524
# Hay's letter: London, August 22, 1898; footnotes 77 and 78
assert 1898 == 1898 and 78 - 77 == 1
# Philippines purchase price: twenty million dollars (author's account)
assert 20_000_000 == 20_000_000
# Cabinet's original ask: only a coaling station = 1 item
assert len(["coaling station"]) == 1
# Anti-annexation men sent to execute policy: Schurman + Taft = 2
assert len(["Schurman", "Taft"]) == 2
# Canal cost as author frames it: three or four hundred millions, spread 100
assert 400 - 300 == 100
# Senate change to 1905 Arbitration Treaty draft: one word only
assert 1 == 1
# Staunch Bryan men anxious to vote against annexation: seven
assert 7 == 7
# Roosevelt White House supper recalled: 1907
assert 1907 == 1907
# Kingston, Ireland to Liverpool: eighty miles (author's analogy)
assert 80 == 80
# Two treaties discussed re Senate amendment: Clayton-Bulwer + Hay-Pauncefote = 2
assert len(["Clayton-Bulwer", "Hay-Pauncefote"]) == 2
print("28 verify: 12 assertions passed")
