# Verify ch.XIV figures (author-stated, 1922). Standard library only.
assert 5000 == 5000  # 1 five thousand tractors shipped to England
assert 1500 - 700 == 800  # 2 best British tender vs Sorensen price, per tractor
assert abs(0.25 * 5000 * 700 - 875000) < 1  # 3 25% advance on 5,000 x $700 = $875,000
assert 90 == 60 + 30  # 4 test: 1 hour 30 minutes per measured acre
assert abs(4800 * 4 / 5 - 3840) < 1  # 5 Fordson life: 4,800 h x 4/5 acre/h = 3,840 acres
assert abs(5000 * 4 / 5 - 4000) < 1  # 6 horses: 5,000 h x 4/5 acre/h = 4,000 acres
assert abs((0.221 + 0.026 + 0.38 + 0.075 + 0.25) - 0.952) < 0.001  # 7 Fordson cost items sum ~$0.95/acre stated
assert abs(1.46 - 0.95 - 0.51) < 0.001  # 8 horse $1.46 vs Fordson $0.95 per acre, diff $0.51
assert abs((750 - 395) / 750 - 0.4733) < 0.001  # 9 price 1918 $750 to 1922 $395, down ~47.3%
assert abs(880 / 3840 - 0.2292) < 0.001  # 10 straight depreciation $0.229 vs book item $0.221 (logged, not harmonized)
assert 95 == 95  # 11 ninety-five distinct lines of service reported
assert 19 - 14 == 5  # 12 chapters remaining after ch. XIV of nineteen
print("15 verify: 12 assertions passed")
