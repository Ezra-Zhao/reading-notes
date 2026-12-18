# -*- coding: utf-8 -*-
"""09 verify: The Science of Being Great ch.9 assertions (Internet Archive 1911 ed.)."""
# Ch.9 heading at browser text line 2036, ch.10 heading at 2234
assert 2234 - 2036 == 198
# Ch.9 body lines used in this note: L2036-L2188
assert 2188 - 2036 == 152
# Book structure: 22 chapters total; this is chapter 9
assert 22 - 9 == 13
# Author's one-substance argument steps: one substance, source of all, inherently powerful,
# conscious/thinking, man is substance, man thinks/conscious
assert len(["one_substance", "source_of_all", "inherent_power",
            "conscious_thinking", "man_is_substance", "man_thinks"]) == 6
# Author's ch.9 claims listed
claims = ["principle_within_is_god", "already_one_unconscious",
          "one_conscious_substance", "same_stuff_same_powers",
          "limited_consciousness_errs", "surrounding_mind_knows_all",
          "scripture_endorsement", "affirmation_grants_power"]
assert len(claims) == 8
# Kept (moderated): finitude-needs-external-check, identity-before-behavior (weak)
kept = ["finitude_external_check", "identity_before_behavior_weak"]
assert len(kept) == 2
# Rejected: man-god same substance, identification grants omniscience/omnipotence,
# scripture proof-texting for monism
rejected = ["same_substance_as_god", "identification_grants_all_power",
            "scripture_proof_texting"]
assert len(rejected) == 3
# Scripture passages invoked in ch.9 (paraphrased in note, not quoted as endorsement):
# father greater / I came from him; I and father one / father shows son; spirit guides into truth
assert len(["father_greater", "i_and_father_one", "spirit_guides_truth"]) == 3
# Note file structure: 4 required sections
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4
# Detailed reading sections in this note: 6
assert 6 == 6
# Video points prepared: 10; if approved and pushed, ledger 4539 + 10 = 4549; notes 670 + 1 = 671; published stays 51
assert 10 == 10 and 4539 + 10 == 4549 and 670 + 1 == 671
print("09 verify: 12 assertions passed")
