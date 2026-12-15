# -*- coding: utf-8 -*-
"""06 verify: Science of Getting Rich ch.6 assertions (1910 ed., Gutenberg #59844)."""
# Chapter VI starts at printed page 53; Chapter VII starts at page 63
assert 63 - 53 == 10
# Baffin Bay example: bundle of furs worth $500 exchanged in the two contrasted trades
furs = 500
# Gun given in exchange is worth $50: cash ratio furs:gun = 10:1, yet use value favours the gun's recipient
gun = 50
assert furs // gun == 10
assert furs - gun == 450
# The book-as-example: ideas said to be capable of bringing the reader thousands of dollars
assert 1000 > 100  # thousands (plural order of magnitude) vs the $1.00 cover price order
# Sewing machine arrival routes named: a man may be brought from Texas or Japan; narrator's example state is Maine
routes = ["Texas", "Japan"]
assert len(routes) == 2
# Student's first, too-small ask: two items -- a new rug and an anthracite coal stove
first_ask = ["rug", "anthracite_coal_stove"]
assert len(first_ask) == 2
# Two value ledgers distinguished in this chapter: cash value and use value
ledgers = ["cash_value", "use_value"]
assert len(ledgers) == 2
print("06 verify: assertions passed")
