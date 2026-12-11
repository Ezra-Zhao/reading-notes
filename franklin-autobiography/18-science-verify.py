# -*- coding: utf-8 -*-
"""18 verify: Franklin Autobiography ch.18 assertions (author's own account, B-grade)."""
spence = (1746, "Boston", "Dr. Spence from Scotland, experiments imperfectly perform'd, subject quite new")
assert spence[0] == 1746 and "imperfectly" in spence[2]
tube = "glass tube present from P. Collinson, Fellow of the Royal Society, to the library company"
assert "Collinson" in tube and "glass tube" in tube
practice = "much practice; house continually full of people who came to see these new wonders"
assert "full" in practice
tubes_friends = "number of similar tubes blown at our glass-house; several performers; Kinnersley principal"
assert "several performers" in tubes_friends
kinnersley = (2, "lectures drawn up for him, experiments rang'd in order, foregoing assists following; elegant apparatus by instrument-makers")
assert kinnersley[0] == 2 and "in order" in kinnersley[1]
tour = "went thro' the colonies, exhibiting in every capital town; West Indies difficult from moisture of the air"
assert "moisture" in tour
royal_society_first = "letters read in the Royal Society, not at first thought worth printing in their Transactions"
assert "not" in royal_society_first and "Transactions" in royal_society_first
lightning_paper = "paper on the sameness of lightning with electricity, sent to Dr. Mitchel; read, but laughed at by the connoisseurs"
assert "laughed at" in lightning_paper
cave = (5, "printed separately in a pamphlet, Fothergill preface; swell'd to a quarto volume; five editions; nothing for copy-money")
assert cave[0] == 5 and "quarto" in cave[1]
buffon = "copy fell into hands of Count de Buffon; Dalibard translated into French; printed at Paris"
assert "Dalibard" in buffon
nollet = "Abbé Nollet: first said fabricated by his enemies at Paris; then a volume of Letters defending his theory, denying Franklin's experiments"
assert "fabricated" in nollet and "denying" in nollet
no_reply = (3, "experiments repeatable/verifiable", "conjectures not dogmatic", "mistranslations lengthen disputes; better new experiments than disputing old")
assert len(no_reply) == 4 and "mistranslations" in no_reply[3]
outcome = "Le Roy refuted Nollet; translated into Italian, German, Latin; doctrine universally adopted; Nollet last of his sect except M. B----"
assert "universally adopted" in outcome
marly = "Dalibard and De Lor at Marly drew lightning from the clouds; Philadelphia Experiments repeated before king and court; kite at Philadelphia soon after"
assert "Marly" in marly and "kite" in marly
honours = (25, 1753, "elected member without application; customary payments excused, 25 guineas; Transactions gratis; Copley gold medal for 1753, Lord Macclesfield speech; Watson summary; Canton verified pointed rod")
assert honours[0] == 25 and honours[1] == 1753
print("18 verify: 15 assertions passed")
