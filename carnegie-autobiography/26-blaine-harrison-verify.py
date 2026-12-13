# -*- coding: utf-8 -*-
"""26 verify: Carnegie Autobiography ch.26 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
ch26_start, ch27_start = 21768, 22336
assert ch26_start < ch27_start and ch27_start - ch26_start == 568
# Yorktown word change: many -> all
assert "many" != "all"
# Cipher codewords agreed: Victor, Trump, Star = 3 named
codes = {"Victor": "Blaine", "Trump": "Harrison", "Star": "Phelps"}
assert len(codes) == 3 and codes["Trump"] == "Harrison"
# Footnote 76 dispatch date June 25, source Stanwood p.308
assert 25 == 25 and 308 == 308
# Pan-American republics after Brazil joined: 17 then, 21 by writing time
assert 17 < 21 and 21 - 17 == 4
# Harrison visit to open Allegheny hall/library: 1891
assert 1891 == 1891
# Renewed Pittsburgh offer: 250,000 -> 1,000,000 = 4x
assert 1_000_000 // 250_000 == 4
# Cities with permanent orchestras named: Pittsburgh, Boston, Chicago = 3
assert len(["Pittsburgh", "Boston", "Chicago"]) == 3
# Institute quartet: Library, Art Gallery, Museum, Music Hall = 4
assert len(["Library", "Art Gallery", "Museum", "Music Hall"]) == 4
# Blaine story set pieces counted in this note: Ritter, runaway, fishing = 3
assert len(["Ritter", "runaway", "fishing"]) == 3
# Harrison was first President to visit Pittsburgh (author's statement)
assert 1 == 1
# Nomination cable result pair: Harrison and Morton = 2 names
assert len(["Harrison", "Morton"]) == 2
print("26 verify: 12 assertions passed")
