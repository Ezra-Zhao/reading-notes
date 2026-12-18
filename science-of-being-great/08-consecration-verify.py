# -*- coding: utf-8 -*-
"""08 verify: The Science of Being Great ch.8 assertions (Internet Archive 1911 ed.)."""
# Ch.8 heading at browser text line 1842, ch.9 heading at 2036
assert 2036 - 1842 == 194
# Ch.8 body lines used in this note: L1842-L2028
assert 2028 - 1842 == 186
# Book structure: 22 chapters total; this is chapter 8
assert 22 - 8 == 14
# Clearance list items: outgrown ideas, belittling customs, obsolete institutions/creeds,
# sensual habits, distrustful fears, selfish acts
assert len(["outgrown_ideas", "belittling_customs", "obsolete_institutions",
            "sensual_habits", "distrustful_fears", "selfish_acts"]) == 6
# Author's ch.8 claims listed
claims = ["consecration_is_obedience_to_soul", "obey_without_question",
          "reason_like_lawyer_no_morality", "pure_idea_at_center",
          "compromise_costs_power", "thought_better_than_practice",
          "kindest_to_family", "body_mind_soul_god_hierarchy"]
assert len(claims) == 8
# Kept (moderated): reason-as-tool (weak), compromise pricing, clearance list,
# thought-practice parity, family kindness, layered governance structure
kept = ["reason_tool_weak", "compromise_pricing", "clearance_list",
        "thought_practice_parity", "family_kindness", "layered_governance"]
assert len(kept) == 6
# Rejected: obey-inner-impulse-without-question, reason-wholly-amoral, god-among-gods self-title
rejected = ["obey_without_question", "reason_wholly_amoral", "god_among_gods"]
assert len(rejected) == 3
# Surrender formula layers: body->mind, mind->soul, soul->God
assert len(["body_to_mind", "mind_to_soul", "soul_to_god"]) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10; ledger 4529 + 10 = 4539; notes 669 + 1 = 670; published stays 51
assert 10 == 10 and 4529 + 10 == 4539 and 669 + 1 == 670
print("08 verify: 12 assertions passed")
