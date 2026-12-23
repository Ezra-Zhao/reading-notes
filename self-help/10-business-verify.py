#!/usr/bin/env python3
"""Verify factual claims in self-help note 10 (Chapter IX, Men of Business)
against the local Gutenberg #935 text. Plain arithmetic / presence checks."""
import pathlib

src = pathlib.Path.home() / "workspace/user/files/smiles-self-help.txt"
text = src.read_text(encoding="utf-8", errors="replace")
lines = text.splitlines()

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS" if cond else "FAIL"), name)

# Chapter boundaries: IX starts line 8373 (1-based), X starts 9169
ck("line 8373 is CHAPTER IX", lines[8372].strip() == "CHAPTER IX.")
ck("line 9169 is CHAPTER X", lines[9168].strip() == "CHAPTER X.")
ck("chapter IX title MEN OF BUSINESS", "MEN OF BUSINESS" in lines[8373])
ck("chapter X title MONEY", "MONEY" in lines[9170] or "MONEY" in "".join(lines[9169:9173]))

ch = "\n".join(lines[8372:9168])
ck("Hazlitt present", "HAZLITT" in ch)
ck("Newton 1694 coinage", "1694" in ch)
ck("Harris 1799 model regiment", "1799" in ch and "model regiment" in ch)
# Assaye numbers
ck("Assaye 1500 British", "1500 British" in ch)
ck("Assaye 5000 sepoys", "5000 sepoys" in ch)
ck("Assaye 20,000 infantry", "20,000 Mahratta infantry" in ch)
ck("Assaye 30,000 cavalry", "30,000 cavalry" in ch)
ck("Assaye age thirty-four", "at thirty-four he won" in ch)
# Peninsula numbers
ck("Peninsula 30,000 British max", "never had more\nthan 30,000 British troops" in ch or "30,000 British troops" in ch)
ck("Peninsula 350,000 French", "350,000 French" in ch)
# Napoleon riding
ck("Napoleon rode 30-40 leagues", "thirty to forty leagues" in ch)
ck("Finkenstein + vol 15", "Finkenstein" in ch and "15th volume" in ch)
ck("Eylau 1807 context", "1807" in ch)
# Farmer / landlord
ck("estate five hundred a-year", "five\nhundred a-year" in ch or "five hundred a-year" in ch.replace("\n"," "))
ck("farmer rent two hundred a-year", "two hundred a-year" in ch)
ck("lease twenty years", "for twenty years" in ch)
# Barclay 10,000l
ck("Barclay 10,000l", "10,000_l._" in ch)
ck("Barclay name", "David Barclay" in ch)
# Nelson quarter hour
ck("Nelson quarter of an hour", "quarter of an hour before my time" in ch)
# Washington secretary watch
ck("Washington watch/secretary", "another watch, or I another secretary" in ch)
# Fox writing master
ck("Fox writing-master", "writing-master" in ch)
# Cecil one thing at a time
ck("Cecil one thing at once", "do only one thing\nat once" in ch or "one thing at once" in ch.replace("\n"," "))
# Scott Hoc age
ck("Scott Hoc age", "_Hoc age_" in ch)
# Melbourne letter
ck("Melbourne letter to Lord John Russell", "MELBOURNE" in ch)
# Arithmetic: Assaye odds
british, sepoys = 1500, 5000
enemy = 20000 + 30000
ck("Assaye total own 6500", british + sepoys == 6500)
ck("Assaye enemy total 50000", enemy == 50000)
ck("Assaye enemy > 7x own", enemy > 7 * (british + sepoys))
# Peninsula ratio
ck("Peninsula French > 11x British", 350000 > 11 * 30000)
# Hanway check NOT in this chapter (guard against cross-chapter bleed)
ck("Hanway not a chapter IX subject", ch.count("Hanway") == 0)

failed = [n for n, ok in checks if not ok]
print(f"\n{len(checks)-len(failed)}/{len(checks)} assertions passed")
assert not failed, f"FAILED: {failed}"
print("ALL OK")
