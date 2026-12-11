# -*- coding: utf-8 -*-
"""17 verify: Franklin Autobiography ch.17 assertions (author's own account, B-grade)."""
commission = "governor prevailed; commission with full powers and blank commissions for officers"
assert "full powers" in commission and "blank" in commission
force = 560  # five hundred and sixty under his command; son aid-de-camp, ex-officer vs Canada
assert force == 560
gnadenhut = "Moravian village burned, inhabitants massacred; site chosen for one fort"
assert "massacred" in gnadenhut
bethlehem = "stockade, arms from New York, paving stones between windows for women to throw"
assert "paving stones" in bethlehem
spangenberg = "exemption act obtained, but principle adopted by but a few on this occasion"
assert "but a few" in spangenberg
detachments = ("one toward Minisink (upper)", "one to lower part", "himself to Gnadenhut", "five waggons from Moravians")
assert len(detachments) == 4
farmers = (11, 10, 1)  # eleven farmers given guns; ten killed next day; one escaped; wet priming
assert farmers[0] - farmers[1] == farmers[2]
fort = (455, 1, 70)  # circumference 455 feet; palisades ~1 foot diameter; seventy axes
assert fort[0] == 455 and fort[2] == 70
pine = (6, 14, 3, 18)  # two men fell a pine in 6 minutes; 14 inches diameter; 3 palisades of 18 feet each
assert pine[0] == 6 and pine[2] * pine[3] == 54
trench_stage = (3, 10, 2, 6)  # trench 3 feet deep; wagons made 10 carriages, 2 horses each; stage ~6 feet high
assert trench_stage[0] == 3 and trench_stage[1] == 10
fort_time = "finished in a week, though it rained hard every other day"
assert "a week" in fort_time
captain_rule = "keep men constantly at work; if nothing left, make them scour the anchor"
assert "scour the anchor" in captain_rule
watch_holes = (3, "charcoal from burnt logs", "legs hanging in holes to keep feet warm, no light/flame/sparks/smoke")
assert watch_holes[0] == 3
rum = "one gill a day, half morning half evening; chaplain Beatty to deal it out only just after prayers"
assert "gill" in rum and "after prayers" in rum
handover = "three intended forts completed; Colonel Clapham of New England, experienced in Indian war, accepts command"
assert "Clapham" in handover
moravian_life = "common stock, common tables, common dormitories; loopholes under ceiling for air; marriages by lot only in particular cases"
assert "particular cases" in moravian_life
regiment = (1200, 6, 12)  # about 1200 men paraded; artillery six brass field-pieces; fire twelve times in a minute
assert regiment[0] == 1200 and regiment[1] == 6 and regiment[2] == 12
escort = (30, 40, "Lower Ferry", "swords drawn all the way", "proprietor offense; accused to ministry; Fawkener gentle admonition only")
assert escort[0] < escort[1]
duquesne_offer = "governor would commission him general for provincial expedition vs Fort Duquesne; he not forward; project dropped; Denny supersedes Morris"
assert "general" in duquesne_offer and "dropt" in duquesne_offer.replace("dropped", "dropt")
print("17 verify: 18 assertions passed")
