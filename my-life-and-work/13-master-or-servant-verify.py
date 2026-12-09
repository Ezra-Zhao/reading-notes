# Verify ch.XII figures (author-stated, 1922). Standard library only.
due = 33_000_000 + 18_000_000 + 7_000_000
assert due == 58_000_000, due  # 1
assert 58_000_000 - 20_000_000 == 38_000_000  # 2 gap
assert 575 - 440 == 135 and abs(135/575 - 0.2348) < 0.001  # 3 price cut
assert 15 - 9 == 6 and abs(6/15 - 0.40) < 1e-9  # 4 men per car
assert 146 - 93 == 53 and abs(53/146 - 0.363) < 0.001  # 5 overhead
assert 20 // 5 == 4 and 100 - 60 == 40  # 6 foreman span x4; phones left 40%
assert 22 - 14 == 8 and abs(8/22 - 0.3636) < 0.001  # 7 cycle ~1/3 (author approx)
assert 60_000_000 // 3 == 20_000_000 and 20_000_000 * 6 // 100 == 1_200_000  # 8
total = 20_000_000 + 24_700_000 + 28_000_000 + 3_000_000 + 3_700_000 + 7_900_000
assert total == 87_300_000, total  # 9 cash table
assert 87_300_000 - 58_000_000 == 29_300_000 and 87_300_000 - 27_300_000 == 60_000_000  # 10 bases differ by 2M, logged not harmonized
assert 40_000_000 * 6 // 100 == 2_400_000 and 2_400_000 / 500_000 == 4.8  # 11 author says ~$4, approx
assert 19 - 12 == 7 and 100_000 * 12 == 1_200_000  # 12 chapters left; monthly output annualized
print("13 verify: 12 assertions passed")
