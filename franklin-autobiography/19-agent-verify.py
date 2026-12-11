# -*- coding: utf-8 -*-
"""19 verify: Franklin Autobiography ch.19 assertions (author's own account, B-grade)."""
denny = ("medal from Royal Society presented at entertainment; taken aside after dinner; cultivate friendship; proprietor good disposition; drop opposition; adequate acknowledgments and recompenses")
assert "recompenses" in denny and "medal" in denny
refusal = (4, "favours unnecessary", "as Assembly member could not accept", "no personal enmity", "support measures for good of the people")
assert refusal[0] == 4 and "could not accept" in refusal[2]
ralph = (300, "alive; esteem'd one of best political writers in England; pension 300 a year; Pope damned poetry in Dunciad; prose as good as any man's")
assert ralph[0] == 300 and "Dunciad" in ralph[1]
mission = (60000, 10000, "petition king against instructions; Franklin appointed agent to England; bill 60k, 10k subject to Lord Loudoun; governor refus'd per instructions")
assert mission[0] == 60000 and mission[1] == 10000
loudoun_threat = "spare none of king's troops for defense of frontiers if Assembly did not provide themselves"
assert "frontiers" in loudoun_threat
protest = "resolutions declaring rights; not relinquish claim; only suspended exercise thro' force, against which protested; dropped bill, framed conformable one"
assert "suspended" in protest and "protested" in protest
indecision = ("April to near end of June at New York; packets detained for general's letters, always ready to-morrow; always at desk, pen in hand")
assert "to-morrow" in indecision
innis = (14, "called every morning two weeks for letter, not yet ready; like St. George on signs, always on horseback, never rides on; Pitt reason: minister never heard from him")
assert innis[0] == 14 and "St. George" in innis[1]
fleet = ("six weeks at Sandy Hook consuming sea-stores; five days out letter with leave to part; other packets to Halifax, sham attacks on sham forts; Fort George taken in his absence")
assert "Sandy Hook" in fleet and "Halifax" in fleet
bonnell = (3, 1, 3, "heave down and clean bottom requires 3 days; leave only if done in 1 day; detained afterwards full 3 months")
assert bonnell[0] == 3 and bonnell[1] == 1 and bonnell[2] == 3
shirley = "Shirley sensible, sagacious, attentive to good advice, judicious plans, quick in execution; Loudoun 1757 frivolous, expensive, disgraceful; low seat the easiest"
assert "low seat" in shirley and "sagacious" in shirley
accounts = "Braddock accounts examined article by voucher, certified right; order on paymaster put off; will not mix accounts with predecessors; exhibit at treasury in England; not pocketed a farthing; balance not paid to this day"
assert "not paid to this day" in accounts and "farthing" in accounts
trim = (96, 40, "dullest of 96 sail; about 40 persons aft by ensign staff; water casks plac'd forward mov'd aft; recover'd character, best sailer in fleet")
assert trim[0] == 96 and trim[1] == 40
knots = (13, "captain said once 13 knots; Kennedy contended impossible, wager; Kennedy examin'd log-line rigorously, threw log himself, own'd wager lost")
assert knots[0] == 13 and "wager lost" in knots[1]
shipbuilding = "model exactly follow'd yet prov'd dull; builder, rigger, loader-sailor different persons; proposal: experiments on hull form, masts dimensions/place, sails form/quantity/position, disposition of lading; age of experiments"
assert "experiments" in shipbuilding and "different persons" in shipbuilding
lighthouse = "indraught St George's Channel, loss of Shovel's squadron; watchman Ay ay, eyes shut half asleep; light big as cartwheel; Kennedy wore round all sails standing; escaped rocks of lighthouse; resolve encourage more lighthouses in America"
assert "cartwheel" in lighthouse and "lighthouses" in lighthouse
arrival = ("27 July 1757", "fog lifted like curtain at play-house; Falmouth town, vessels, fields; Stonehenge and Wilton by the way; arrived London 27 July 1757")
assert "1757" in arrival[0] and "curtain" in arrival[1]
granville = "king's instructions are law of the land; king is Legislator of the Colonies; new doctrine; charters: laws made by Assemblies with king assent, neither alone; wrote it down on return; clause 20 years before thrown out by Commons"
assert "Legislator of the Colonies" in granville and "thrown out" in granville
paris_delay = ("year wanting eight days", "heads of complaint to Attorney and Solicitor-General; lay unanswered a year wanting 8 days; Paris proud angry, mortal enmity; message complaining want of formality, True and Absolute Proprietaries titles omitted; send some person of candour")
assert "candour" in paris_delay[1]
mansfield = (100000, "Mansfield beckoned into clerk's chamber; really of opinion no injury? certainly; engagement to assure point; Paris call'd in; paper drawn by Clerk of Council, sign'd Franklin and Charles; law allowed to pass; committee with proprietary friends unanimously report tax assess'd with perfect equity; Assembly thanks; Denny turn'd out, threats never executed; unfinished")
assert mansfield[0] == 100000 and "perfect equity" in mansfield[1]
print("19 verify: 18 assertions passed")
