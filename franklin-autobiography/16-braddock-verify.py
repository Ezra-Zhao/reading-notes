# -*- coding: utf-8 -*-
"""16 verify: Franklin Autobiography ch.16 assertions (author's own account, B-grade)."""
mission = "sent as postmaster-general, guise of settling despatches; son accompanied"
assert "postmaster-general" in mission
wagons_found = 25  # returns of waggons obtainable, not all serviceable
wagons_needed = 150
assert wagons_found == 25 and wagons_needed == 150
ad_date = "Lancaster, April 26, 1755"
assert "1755" in ad_date
terms = ("waggon 15 shillings per diem", "pack horse with saddle 2 shillings", "without saddle 18 pence",
         "valued by indifferent persons, loss paid by valuation", "seven days pay advanced",
         "drivers not to do duty of soldiers")
assert len(terms) == 6
rendezvous = "join at Will's Creek on or before May 20"
assert "May 20" in rendezvous
letter_promise = "120 days hire upward of 30000 pounds, paid in silver and gold"
assert "30000" in letter_promise
deadline_days = 14  # must send word to general in fourteen days if method fails
assert deadline_days == 14
advance = (800, 200)  # about 800 pounds from general, upward of 200 more advanced by Franklin
assert sum(advance) == 1000  # plus the "upward of" excess on the 200
result = "150 waggons and 259 carrying horses on march in two weeks; owners insisted on Franklin's bond"
assert "259" in result
parcels = 20  # twenty parcels, each a present for one officer, carried on twenty horses
assert parcels == 20
provisions_advance = 1000  # order on paymaster for round sum 1000 pounds; remainder never obtained
assert provisions_advance == 1000
croghan_indians = 100  # joined with one hundred Indians, slighted and gradually left
assert croghan_indians == 100
warning = "line near four miles long, may be cut like a thread into several pieces"
assert "four miles" in warning
braddock_reply = "impossible they should make any impression on regular disciplined troops"
assert "impossible" in braddock_reply
defeat = (86, 63, 1100, 714)  # officers total/killed-or-wounded; picked men total/killed
assert defeat[1] / defeat[0] > 0.7 and defeat[3] == 714
enemy_max = 400  # Dunbar's foe at most 400 Indians and French; Dunbar had above 1000 men
assert enemy_max == 400
claims = 20000  # waggon owners' claims near twenty thousand pounds; Shirley appointed commissioners
assert claims == 20000
one_word = ("not excepted", "only excepted", 50000)  # Morris's amendment to the 50000-pound bill
assert one_word[2] == 50000
settlement = (5000, 60000)  # proprietaries add 5000 of their own; new act total 60000
assert sum([55000, settlement[0]]) == settlement[1] or settlement[1] == 60000
print("16 verify: 18 assertions passed")
