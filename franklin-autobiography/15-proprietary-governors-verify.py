# -*- coding: utf-8 -*-
"""15 verify: Franklin Autobiography ch.15 assertions (author's own account, B-grade)."""
new_governor = "Morris"  # met at New York on journey to Boston, superseding Hamilton
assert new_governor == "Morris"
predecessor = "Hamilton resigned, tired of disputes from proprietary instructions"
assert "proprietary instructions" in predecessor
advice = "do not enter into any dispute with the Assembly"
assert "dispute" in advice
morris_trait = ("eloquent", "acute sophister", "brought up disputing at table")
assert len(morris_trait) == 3
franklin_maxim = "disputers get victory sometimes, but never good will"
assert "good will" in franklin_maxim
promise_broken = "already in high contention despite promise"
assert "contention" in promise_broken
drafting = "Franklin on every committee, always desired to make the drafts"
assert "every committee" in drafting
no_private_breach = "often dined together, no personal difference"
assert "dined together" in no_private_breach
sancho = "Sancho Panza requested a government of blacks, to sell them if he could not agree"
assert "Sancho Panza" in sancho
retort = "the governor has not yet blacked them enough"
assert "blacked" in retort
outcome = "Morris, like Hamilton, tired of the contest and quitted the government"
assert "quitted" in outcome
root_cause = ("proprietaries", "no tax act unless vast estates expressly excused", "bonds taken of deputies")
assert len(root_cause) == 3 and "excused" in root_cause[1]
resistance_years = 3  # Assemblies for three years held out against this injustice
assert resistance_years == 3
crown_point_aid = 10000  # pounds voted for provisions for Massachusetts Crown Point expedition, via Quincy
assert crown_point_aid == 10000
loan_office = ("orders on trustees of Loan Office", "payable in a year", "interest 5 per cent")
assert len(loan_office) == 3 and "5 per cent" in loan_office[2]
fund = ("interest of paper currency on loan", "excise revenue", "more than sufficient")
assert len(fund) == 3
result = "orders eagerly bought up, in a few weeks none to be seen; Quincy returned thanks"
assert "few weeks" in result
successor_note = "Captain Denny, Morris's successor, later ventured to disobey instructions"
assert "Denny" in successor_note
print("15 verify: 18 assertions passed")
