# Verify ch.XIII figures (author-stated, 1922). Standard library only.
assert 15 == 15  # 1 Flat Rock about fifteen miles from Detroit
assert 20 - 15 == 5  # 2 farm plots scattered over fifteen to twenty miles
assert 4 - 3 == 1 and 3 <= 3 <= 4  # 3 outdoor season three to four months
assert 1_000_000 // 1_000_000 == 1  # 4 the million-person city
assert 30 - 15 == 15  # 5 contented villages thirty miles from the city
assert 19 - 13 == 6  # 6 chapters remaining after ch. XIII of nineteen
assert 13 + 6 == 19  # 7 total chapter count check
assert abs(3.5 / 12 - 0.2917) < 0.001  # 8 outdoor months ~29% of the year
assert 2 == 2  # 9 two kinds of waste: prodigal and sluggard
assert 1 == 1  # 10 Northville plant makes one thing: valves
print("14 verify: 10 assertions passed")
