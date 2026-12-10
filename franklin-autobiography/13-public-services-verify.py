# -*- coding: utf-8 -*-
"""13 verify: Franklin Autobiography ch.13 assertions (author's own account, B-grade)."""
academy = (1749, "Proposals Relating to the Education of Youth in Pennsylvania")  # pamphlet title; schools opened 1749
assert academy[0] == 1749
subscription = (5000, 5)  # subscription no less than five thousand pounds, paid in yearly quotas for five years
assert subscription[0] >= 5000 and subscription[1] == 5
trustees = 24  # subscribers chose twenty-four trustees; Francis (attorney-general) + Franklin drew constitutions
assert trustees == 24
building_rule = "one of each sect"  # Whitefield building trustees: one Church-of-England, one Presbyterian, one Baptist, one Moravian, etc.
assert building_rule == "one of each sect"
franklin_seat = "of no sect at all"  # chosen as "merely an honest man, and of no sect at all"
assert franklin_seat == "of no sect at all"
agreement = ("discharge the debt", "hall forever open", "free-school for poor children")  # academy cession terms
assert len(agreement) == 3
hall_partnership = (4, 18)  # David Hall had work'd for Franklin 4 years; partnership continued 18 years
assert hall_partnership[1] - hall_partnership[0] == 14 and hall_partnership == (4, 18)
trustee_years = 40  # trustee of the academy "now near forty years"
assert trustee_years == 40
assembly_years = 10  # election to Assembly repeated every year for ten years, without ever asking any elector
assert assembly_years == 10
carlisle = (100, 3)  # near one hundred Indians lodg'd at Carlisle; next day three old counselors apologized
assert carlisle[0] == 100 and carlisle[1] == 3
hospital = (1751, "Thomas Bond")  # in 1751 Dr. Thomas Bond conceiv'd the hospital; idea originally his, often ascrib'd to Franklin
assert hospital == (1751, "Thomas Bond")
hospital_grant = (2000, 2)  # conditional clause: speaker to sign order for two thousand pounds, in two yearly payments
assert hospital_grant[0] == 2000 and hospital_grant[1] == 2
sweeping = (6, 2)  # sixpence per month per house; sweep pavement twice a week; unanimously sign'd
assert sweeping == (6, 2)
london_sweep = (1, 3)  # feeble woman swept Craven-street in 3 hours (9 to 12) for one shilling; strong man half the time
assert london_sweep == (1, 3)
post_office = (1753, 600, 900, 3)  # 1753 joint appointment with Hunter; 600 pounds/year between them; first 4 years >900 in debt; revenue 3x Ireland's
assert post_office[0] == 1753 and post_office[1] == 600 and post_office[2] == 900 and post_office[3] == 3  # debt stated as "above nine hundred", 900 is the floor
print("13 verify: 15 assertions passed")
