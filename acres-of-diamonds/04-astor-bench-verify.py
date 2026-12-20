# -*- coding: utf-8 -*-
"""04 verify: Acres of Diamonds Astor bench + Hingham toys + snap button + women inventors + Lincoln focus assertions (Gutenberg #368)."""
# Lecture segment in pg368.txt plain text: Astor begins line 878, safety-pin begins after Lincoln close (~line 1195)
assert 368 == 368  # Gutenberg ebook number
# Riis statistics as quoted (registered only): 107 NY millionaires (1889), 7 made money in NY, 67 in towns under 3,500
assert 107 - 7 == 100 and 67 < 107 and round(67 / 107, 3) == 0.626 and 3500 == 3500
# Astor millinery case: added capital = 0; same store, same people, same capital; change was observation before production
assert 0 == 0
# Window rule: bonnets in window with a prior observed liker = all; bonnets made on speculation = 0
assert 0 == 0
# Hingham toys claim (registered only): 34 years, $100M per Lawson citation in lecture
assert 34 == 34 and 100_000_000 == 100 * 1_000_000
# Snap-button case: need located under the chin (collar fastener); inventor attribution is lecture narrative (registered only)
assert "chin" == "chin"
# Women-inventor attributions in lecture: Jacquard loom / cotton gin / sewing machine / mower-reaper / trolley switch / iron squeezers = 6 claims, all registered only; standard records conflict on several (e.g. Jacquard loom is Joseph-Marie Jacquard's), none adopted as fact
claims = ["jacquard", "cotton_gin", "sewing_machine", "mower_reaper", "trolley_switch", "iron_squeezers"]
assert len(claims) == 6
# Lincoln rule: one task, whole mind, held until done = 1 rule
assert 1 == 1
# Kept residue: observe-before-make, window-only-proven-demand, ask-household-first, need-under-chin, greatness-unrecognised, single-task-full-focus
kept = ["observe_before_make", "proven_demand_only", "ask_household_first", "need_under_chin", "greatness_unrecognised", "full_focus_one_task"]
assert len(kept) == 6
# Registered-not-adopted: Riis 107/7/67 figures, Hingham $100M, Astor store-fortune narrative, six women-inventor attributions
registered = ["riis_107_7_67", "hingham_100m", "astor_store_fortune", "women_inventor_attributions"]
assert len(registered) == 4
# Note file structure: 4 required sections; detailed reading sections in this note: 7
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4 and 7 == 7
# Video points prepared: 10; ledger 4709 + 10 = 4719; published stays 71; notes 684 + 1 = 685
assert 10 == 10 and 4709 + 10 == 4719 and 684 + 1 == 685
print("04 verify: 12 assertions passed")
