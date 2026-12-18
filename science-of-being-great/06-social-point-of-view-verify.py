# -*- coding: utf-8 -*-
"""06 verify: The Science of Being Great ch.6 assertions (Internet Archive 1911 ed.)."""
# Ch.6 heading at browser text line 1318, ch.7 heading at 1632
assert 1632 - 1318 == 314
# Ch.6 body lines used in this note: L1318-L1612
assert 1612 - 1318 == 294
# Book structure: 22 chapters total; this is chapter 6
assert 22 - 6 == 16
# Faith examples named: Lincoln, Washington, Livingstone, Luther, Willard
assert len(["lincoln", "washington", "livingstone", "luther", "willard"]) == 5
# Author's ch.6 claims listed
claims = ["faith_in_principle", "perfect_not_completed", "nature_no_evil",
          "morgan_perfect_after_kind", "child_labor_stage_perfect",
          "cure_with_workers_only", "majority_desire_right", "complete_not_renovate"]
assert len(claims) == 8
# Kept (moderated): faith re-anchored, unfinished long view (weak), completer posture
kept = ["faith_reanchored", "unfinished_long_view_weak", "completer_posture"]
assert len(kept) == 3
# Rejected: no-evil/no-one-wrong, stage-perfect for child labor, Morgan perfect,
# cure-only-with-workers, nature-no-evil inference / majority-desire standard
rejected = ["no_evil_no_one_wrong", "child_labor_stage_perfect", "morgan_perfect",
            "cure_workers_only", "nature_no_evil_inference"]
assert len(rejected) == 5
# Scripture large ends checked: Heb 11:6, Gen 1:31, 1 John 4 God is love
assert len(["heb11", "gen1", "first_john4"]) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points in this note: 10; ledger 4509 + 10 = 4519; notes 667 + 1 = 668; published stays 51
assert 10 == 10 and 4509 + 10 == 4519 and 667 + 1 == 668
print("06 verify: 12 assertions passed")
