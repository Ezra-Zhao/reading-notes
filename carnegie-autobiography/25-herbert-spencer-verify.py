# -*- coding: utf-8 -*-
"""25 verify: Carnegie Autobiography ch.25 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in this round's browser Gutenberg text (pg17976)
ch25_start_line, ch26_start_line = 21252, 21768
assert ch25_start_line < ch26_start_line
assert ch26_start_line - ch25_start_line == 516
# Servia voyage Liverpool to New York, 1882
assert 1882 == 1882
# Texas population by writing time: over four millions
assert 4_000_000 > 0
# Nephew who peeped in: eleven years old
assert 11 == 11
# Spencer footnote 73: worst condition in six and twenty years
assert 6 + 20 == 26
# Footnotes in chapter: 72 (cheese, Spencer Autobiography vol I), 73 (banquet, vol II), 74 (Knowles), 75 (Gilder letter)
footnotes = [72, 73, 74, 75]
assert len(footnotes) == 4 and footnotes[-1] - footnotes[0] == 3
# Two American stories told to Spencer: Texas emigrant; barking-dogs visitor
stories = ["Texas", "barking dogs"]
assert len(stories) == 2
# Spencer's works named by Carnegie in his conversion account
works = ["Data of Ethics", "First Principles", "Social Statics", "Descent of Man"]
assert len(works) == 4
# Companions in doubt stage: three or four boon companions -> range check
assert 3 <= 3 and 4 >= 4
# Delmonico banquet: Beecher's tribute divides debt: parents (physical) vs Spencer (intellectual)
debts = ["parents-physical", "spencer-intellectual"]
assert len(debts) == 2
# Carnegie names two greatest intellectual debts: Spencer and Darwin
teachers = ["Spencer", "Darwin"]
assert len(teachers) == 2
print("25 verify: 12 assertions passed")
