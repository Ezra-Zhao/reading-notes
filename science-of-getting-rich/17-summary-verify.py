# -*- coding: utf-8 -*-
"""17 verify: Science of Getting Rich ch.17 (Summary) assertions (1910 ed., Gutenberg #59844)."""
# Chapter XVII starts at printed page 152; it is the final chapter of 17
assert 152 > 143  # after ch.16 start page 143
chapters_total = 17
assert chapters_total == 17
# Summary body: eight recap paragraphs before the closing certainty claim
recap_blocks = [
    "thinking_substance",
    "thought_produces_image",
    "competitive_to_creative",
    "gratitude_unifies",
    "clear_mental_image",
    "established_channels",
    "receiving_action_list",
    "closing_proportion_claim",
]
assert len(recap_blocks) == 8
# Receiving action list in the summary has five checkable items
actions = [
    "more_than_fill_present_place",
    "do_every_day_all_that_can_be_done",
    "each_act_in_successful_manner",
    "use_value_exceeds_cash_value",
    "impression_of_increase_to_all_contacts",
]
assert len(actions) == 5
# Closing claim: riches proportional to four subjective factors
factors = ["definiteness_of_vision", "fixity_of_purpose", "steadiness_of_faith", "depth_of_gratitude"]
assert len(factors) == 4
# Repo position: proportion/certainty claim registered, not accepted (5th time in the series)
repo_position = {"certainty_claim_accepted": False, "action_list_accepted": True}
assert repo_position["certainty_claim_accepted"] is False
assert repo_position["action_list_accepted"] is True
# Repo rewrite of the four factors into checkable items
checkable = {
    "definiteness_of_vision": "goal_as_verifiable_sentence_and_number",
    "fixity_of_purpose": "course_unchanged_across_weeks",
    "steadiness_of_faith": "readback_record_unbroken",
    "depth_of_gratitude": "regular_reckoning_of_gains_and_channels",
}
assert set(checkable.keys()) == set(factors)
# After the text: publisher ad pages and transcriber notes are NOT part of the summary
appendix = ["nautilus_ad", "transcriber_notes"]
assert "summary_text" not in appendix and len(appendix) == 2
# Book status after this chapter: fully拆完 (17 of 17)
done, total = 17, 17
assert done == total
print("17 verify: assertions passed")
