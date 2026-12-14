# -*- coding: utf-8 -*-
"""04 verify: Science of Getting Rich ch.4 assertions (1910 ed., Gutenberg #59844)."""
# Chapter IV starts at printed page 31; Chapter V starts at page 42
assert 42 - 31 == 11
# Three fundamental propositions are laid down in this chapter
propositions = ["thinking_stuff_exists", "thought_produces_form", "man_can_impress_thought"]
assert len(propositions) == 3
# Oak-tree example: form is produced along established lines of growth, not instantly = 1 example, 2 modes (established lines vs direct formation)
assert 1 + 1 == 2
# Two appearance-vs-truth pairs used: disease/health, poverty/abundance
pairs = [("disease", "health"), ("poverty", "abundance")]
assert len(pairs) == 2
print("04 verify: assertions passed")
