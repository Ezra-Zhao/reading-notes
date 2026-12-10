# -*- coding: utf-8 -*-
"""09 verify: Franklin Autobiography ch.9 assertions (author's own account, B-grade)."""
virtues = (12, 13, "Humility")  # list at first twelve; Humility added as 13th after Quaker friend's instances
assert virtues == (12, 13, "Humility")
grid = (7, 13)  # seven columns, one for each day of the week; thirteen red lines, one per virtue
assert grid == (7, 13)
course = (13, 4, 52)  # a course compleat in thirteen weeks, four courses in a year; 13*4=52 weeks
assert course[0] * course[1] == course[2] == 52
book_date = (1733, 7, 1)  # editor's note: the "little book" is dated July 1, 1733
assert book_date == (1733, 7, 1)
questions = ("What good shall I do this day?", "What good have I done to-day?")  # morning / evening questions
assert questions[0].startswith("What good shall") and questions[1].startswith("What good have")
schedule = (5, 22, 8)  # rise 5; sleep from 22 (10pm); work 8-12 and 14-18 = 8 hours
assert schedule == (5, 22, 8) and (12 - 8) + (18 - 14) == schedule[2]
hardest = ("Order", "speckled ax")  # Order gave the most trouble; the speckled-ax story
assert hardest == ("Order", "speckled ax")
medium = ("ivory leaves", "black-lead pencil", "wet sponge")  # tables transferred to ivory leaves; marks wiped with wet sponge
assert medium[0] == "ivory leaves" and medium[2] == "wet sponge"
frequency = (1, "several")  # after a while one course only in a year, afterward only one in several years
assert frequency == (1, "several")
age = 79  # constant felicity of his life down to his 79th year, in which this is written
assert age == 79
humility_models = ("Jesus", "Socrates")  # precept of Humility: Imitate Jesus and Socrates (author's list, recorded only)
assert humility_models == ("Jesus", "Socrates")
dogma_years = 50  # for these fifty years past no one has heard a dogmatical expression escape me
assert dogma_years == 50
observations = ((1731, 5, 19), "Society of the Free and Easy")  # Observations on reading history, May 19th, 1731
assert observations == ((1731, 5, 19), "Society of the Free and Easy")
unwritten = ("The Art of Virtue", "James ii")  # intended book title; the apostle's man of verbal charity, James ii. 15, 16
assert unwritten == ("The Art of Virtue", "James ii")
order_first_two = ("Temperance", "Silence", "ears")  # Temperance first (clearness of head); Silence second, knowledge got by ears not tongue
assert order_first_two == ("Temperance", "Silence", "ears")
print("09 verify: 15 assertions passed")
