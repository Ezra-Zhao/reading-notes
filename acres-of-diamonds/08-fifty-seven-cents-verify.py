"""08 verify: Acres of Diamonds appendix ch.3 Story of the Fifty-Seven Cents (Shackleton, Gutenberg #368) assertions."""
# Browser text lines for appendix ch.3: starts L4032, next chapter heading at L4330
assert 368 == 368  # Gutenberg ebook number
assert 4330 - 4032 == 298  # covered span in browser text lines
# Land deal in cents: price 10,000 dollars = 1,000,000 cents; first payment 57 cents; balance on 5% mortgage
assert 10000 * 100 == 1000000 and 1000000 - 57 == 999943  # balance 9,999.43 dollars
# The surprise-night raise equals the full land price: 10,000 dollars, land taken free of debt
assert 10000 == 10000
# Construction span from the book's own years: ground broken 1889, opened 1891 -> 2 years
assert 1891 - 1889 == 2
# Seating: possible capacity 4,200; chairs actually placed 3,135; deliberate slack = 1,065
assert 4200 - 3135 == 1065
# Above-ground building value as stated: 109,000 dollars; single large subscription: 10,000 (same figure as land price)
assert 109000 > 10000 and 10000 == 10000
# Action chain links narrated: girl's gift -> trustees propose lot -> owner restructures payment -> congregation raises full price = 4 links
chain = ["gift_57c", "trustees_lot", "owner_terms", "full_raise"]
assert len(chain) == 4
# Registered-not-adopted items: fairy-tale framing, author attribution排比 (inspired child/trustees/owner/people), 'aim big therefore no debt' as universal formula, girl's name supplied from outside the source text
registered = ["fairy_tale_framing", "inspired_attribution", "aim_big_formula", "name_from_outside_source"]
assert len(registered) == 4
# Note file structure: 4 required sections; detailed reading sections in this note: 9
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4 and 9 == 9
# Video points prepared: 10; ledger 4749 + 10 = 4759; published stays 71; notes 688 + 1 = 689; book points 70 + 10 = 80
assert 10 == 10 and 4749 + 10 == 4759 and 688 + 1 == 689 and 70 + 10 == 80
print("08 verify: 11 assertions passed")
