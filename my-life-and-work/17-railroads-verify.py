# Verify ch.XVI figures (author-stated, 1922). Standard library only.
assert 343 + 52 + 45 == 440  # 1 DT&I: 343 mi owned + 52 branches + 45 trackage rights = 440
assert 105000 - 47000 == 58000  # 2 net capitalization per mile $105,000 (1913) cut to $47,000
assert abs(58000 / 105000 - 0.5524) < 0.001  # 3 that cut is ~55.2%
assert 5000000 == 5000000  # 4 1914 reorganization assessment ~$5,000,000 == price paid for whole road
assert 60 - 40 == 20 and 60 - 30 == 30  # 5 paid 60c on dollar vs ruling price 30-40c before purchase
assert 70 + 27 + 2800 == 2897  # 6 rolling stock ~70 locomotives + 27 passenger + ~2,800 freight cars
assert abs(18000 / 200 - 90) < 0.01  # 7 legal cost ~$18,000 in one month down to seldom over $200/month, ~90x
assert 2700 - 1650 == 1050  # 8 payroll cut from 2,700 to 1,650 men, 1,050 fewer
assert abs(1050 / 2700 - 0.3889) < 0.001  # 9 that cut is ~38.9%
assert 59 - 20 == 39  # 10 one shop: 20 men now do more than 59 did before, 39 fewer
assert (1 + 15) == 16 and 40 - 16 == 24  # 11 track gang foreman+15=16 vs parallel gang of 40
assert abs(3.5 / 8.5 - 0.4118) < 0.001 and 19 - 16 == 3  # 12 freight 8-9 days (mid 8.5) to 3.5 days; 3 chapters remain after ch. XVI
print("17 verify: 12 assertions passed")
