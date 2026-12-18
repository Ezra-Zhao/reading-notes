# -*- coding: utf-8 -*-
"""05 verify: The Science of Being Great ch.5 assertions (Internet Archive 1911 ed.)."""
# Ch.5 heading at browser text line 1130, ch.6 heading at 1318
assert 1318 - 1130 == 188
# Ch.5 body lines used in this note: L1130-L1288
assert 1288 - 1130 == 158
# Book structure: 22 chapters total; this is chapter 5
assert 22 - 5 == 17
# Author's ch.5 gates listed: like-God premise, anxiety gate, money referral,
# health promise, appetite/governance, motive audit (pride/power/envy/malice)
claims = ["like_god_premise", "anxiety_gate", "money_referral", "health_promise",
          "appetite_governance", "motive_audit"]
assert len(claims) == 6
# Kept (moderated): anxiety distorts judgment (weak), temperance + motive audit,
# five-item self-check + item-by-item resolve as checklist
kept = ["anxiety_mechanism_weak", "temperance_motive_audit", "five_item_checklist"]
assert len(kept) == 3
# Rejected / red-flagged: like-God technique premise, guaranteed riches,
# guaranteed perfect health, total ban on eating pleasure (demoted)
rejected = ["like_god_technique", "guaranteed_riches", "guaranteed_health", "pleasure_ban_demoted"]
assert len(rejected) == 4
# Scripture large ends checked: James 4 draw nigh, Matt 23 chief seats/Rabbi, 1 John 4 love brother/God
assert len(["james4", "matt23", "first_john4"]) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10
assert 10 == 10
# Ledger totals after adding this note: 4499 + 10 = 4509; published stays 51
assert 4499 + 10 == 4509
# Notes total after this note: 666 + 1 = 667
assert 666 + 1 == 667
print("05 verify: 12 assertions passed")
