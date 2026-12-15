# -*- coding: utf-8 -*-
"""08 verify: Science of Getting Rich ch.8 assertions (1910 ed., Gutenberg #59844)."""
# Chapter VIII starts at printed page 71; Chapter IX starts at page 80
assert 80 - 71 == 9
# The method rests on three layers in this chapter: clear picture, purpose, faith
layers = ["clear_picture", "purpose", "faith"]
assert len(layers) == 3 and layers[0] == "clear_picture" and layers[-1] == "faith"
# Wireless-message analogy: a coherent sentence, not alphabet order, not random words
message_forms = ["alphabet_in_order", "random_dictionary_words", "coherent_sentence"]
assert len(message_forms) == 3 and message_forms[-1] == "coherent_sentence"
# Navigation analogies for holding the picture: sailor's port, steersman's compass,
# magnetic pole holding the compass needle
analogies = ["sailor_port", "steersman_compass", "magnetic_pole_needle"]
assert len(analogies) == 3
# Two Jesus sayings quoted in this chapter: Mark 11:24 (believe that ye receive)
# and Matthew 6:7-8 (vain repetitions / Father knoweth)
quotes = ["mark_11_24", "matthew_6_7_8"]
assert len(quotes) == 2
# What is explicitly NOT required: concentration exercises, set prayer/affirmation
# times, going into the silence, occult stunts -> 4 items dismissed
not_required = ["concentration_exercises", "set_prayer_times", "the_silence", "occult_stunts"]
assert len(not_required) == 4
# Prayer answered not by faith while talking, but by faith while working -> 2 modes
prayer_modes = ["while_talking", "while_working"]
assert len(prayer_modes) == 2 and prayer_modes[-1] == "while_working"
# Dreamer vs scientist: difference in the use of imagination = faith and purpose
difference = ["faith", "purpose"]
assert len(difference) == 2
# Present-ownership illustrations after forming the vision: live in the new house,
# wear the fine clothes, ride in the automobile, go on the journey -> 4
illustrations = ["new_house", "fine_clothes", "automobile", "journey"]
assert len(illustrations) == 4
print("08 verify: assertions passed")
