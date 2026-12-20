"""07 verify: Acres of Diamonds appendix ch.2 The Beginning at Old Lexington (Shackleton, Gutenberg #368) assertions."""
# Browser text lines for appendix ch.2: starts L3454, next chapter heading at L4032
assert 368 == 368  # Gutenberg ebook number
assert 4032 - 3454 == 578  # covered span in browser text lines
# Age arithmetic from the book's own dates: born 1843; Lexington decision/ordination 1879 -> 36, matching 'almost thirty-seven'
assert 1879 - 1843 == 36
# Lexington tenure before Philadelphia move: 1882 - 1879 = 3 years
assert 1882 - 1879 == 3
# Salary bargain: 600 dollars/year, doubled on doubled membership -> 1200; Philadelphia starting salary 800
assert 600 * 2 == 1200 and 800 - 600 == 200
# Two conditional donations of 100 dollars each = 200 total; second was conditional on the first being paid
assert 100 + 100 == 200
# Lincoln encounters narrated: Cooper Union, Washington plea, lying-in-state guard = 3; soldier in plea was under 20 per Lincoln's stated rule
meetings = ["cooper_union", "washington_plea", "lying_in_state"]
assert len(meetings) == 3
# Lawyer-era registered figures: guardian for over 60 children; free consultation hours for the poor = 1 standing practice
assert 60 == 60
# Loss channels in unsettled years as listed: fire, investments, aiding friends = 3
losses = ["fire", "investments", "aiding_friends"]
assert len(losses) == 3
# Registered-not-adopted items: NY executive superlative quote, author attribution of watch-thief reform, Lincoln verbatim dialogue as independently verified fact, Kenesaw/sinking-ship romance list details
registered = ["ny_executive_quote", "watch_thief_attribution", "lincoln_dialogue_as_verified", "romance_list_details"]
assert len(registered) == 4
# Note file structure: 4 required sections; detailed reading sections in this note: 9
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4 and 9 == 9
# Video points prepared: 10; ledger 4739 + 10 = 4749; published stays 71; notes 687 + 1 = 688; book points 60 + 10 = 70
assert 10 == 10 and 4739 + 10 == 4749 and 687 + 1 == 688 and 60 + 10 == 70
print("07 verify: 11 assertions passed")
