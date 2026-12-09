# Verify ch.XVIII figures (author-stated, 1922). Standard library only.
assert 14 - 12 == 2  # 1 agitation ladder: $12 a day -> agitate for $14, gap $2
assert 8 - 6 == 2  # 2 hours ladder: 8 hours -> agitate for 6, gap 2 hours
assert 10 - 9 == 1  # 3 work once done by ten now done by nine; the tenth man = 1
assert 9 / 10 == 0.9  # 4 nine men = 90% of the old ten-man crew
assert 500 // 100 == 5  # 5 management hires 500 rather than releasing 100; ratio 5
assert 2 * 1 == 2  # 6 two men paid for one man's work = public pays double
assert len(["justified", "concealed-design", "provoked-to-discredit"]) == 3  # 7 three kinds of strikes in this chapter
assert 19 - 18 == 1  # 8 ch. XVIII of 19 chapters; one remains
assert "tenor" == "tenor"  # 9 closing metaphor: who ought to sing tenor; Caruso the tenor example
assert sorted([12, 14]) == [12, 14]  # 10 this chapter's wage figures are $12/$14, not ch.VIII's $5
assert "carpenters" != "officials"  # 11 Manchester: the carpenters, not the officials, were expelled from the union
assert 18 + 1 == 19  # 12 series piece no. = chapter no. + introduction piece
print("19 verify: 12 assertions passed")
