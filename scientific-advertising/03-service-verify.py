#!/usr/bin/env python3
"""Verify factual claims in scientific-advertising note 03 (Chapter 3) against local IA text."""
import pathlib
src = pathlib.Path.home() / "workspace/user/files/sources/scientific-advertising.txt"
text = src.read_text(encoding="utf-8", errors="replace")
lines = text.splitlines()
checks = []
def ck(name, cond):
    checks.append((name, bool(cond))); print(("PASS" if cond else "FAIL"), name)
ck("line 700 is Chapter 3 heading", lines[699].strip() == "Chapter 3")
ck("line 861 is Chapter 4 heading", lines[860].strip() == "Chapter 4")
ck("chapter 3 title Offer Service", "Offer Service" in "\n".join(lines[699:720]))
ck("chapter 4 title Mail Order", "Mail Order Advertising" in "\n".join(lines[860:880]))
ch = "\n".join(lines[699:861])
flat = " ".join(ch.split())
ck("selfish seek service care nothing interest profit common costly mistake", "selfish" in flat and "care nothing about your interest" in flat and "seek service for themselves" in flat and "common mistake" in flat)
ck("buy my brand give me trade let me have money not popular", "Buy my brand" in flat and "not a popular appeal" in flat)
ck("best ads ask no one to buy useless no price no dealers", "best ads ask no one to buy" in flat and "do not quote a price" in flat)
ck("entirely service wanted information advantages sample first package approval no cost risk", "based entirely on service" in flat and "wanted information" in flat and "without any cost or" in flat)
ck("seem altruistic knowledge of human nature led to buy", "seem altruistic" in flat and "knowledge of human nature" in flat)
ck("good salesman not cry name pictures customer side natural result buy", "good salesman" in flat and "pictures the customer" in flat)
ck("brush maker 2000 canvassers house to house enormously successful difficult", "2,000 canvassers" in flat and "enormously" in flat)
ck("sent to give you a brush take your choice smiles reciprocate order", "give you a brush" in flat and "take your choice" in flat and "reciprocate" in flat)
ck("coffee wagons 500 cities half-pound try come back ask how like", "500 cities" in flat and "half-pound of" in flat and "coffee" in flat)
ck("not ask order kitchen utensil five cents each pound paid", "five cents on each pound" in flat and "kitchen utensil" in flat)
ck("sewing machine motor any dealer week use man show operate no cost obligation nine in ten sales", "sewing machine motor" in flat and "nine in ten" in flat and "without cost or obligation" in flat)
ck("cigar smoke ten keep or return books typewriters washing machines cabinets vacuum no prepayment use week", "Smoke ten" in flat and "Use them a week" in flat and "typewriters" in flat and "vacuum" in flat)
ck("mail merchandise sent subject to return", "subject to return" in flat)
ck("common principles most ignorant peddler salesman-in-print blazons name drive people to stores", "most ignorant peddler" in flat and "Drive people to" in flat)
ck("coaxed not driven please themselves fewer mistakes never forgotten", "coaxed but not driven" in flat and "please themselves" in flat)
ck("author hopkins title in source head", "Claude C. Hopkins" in text and "Scientific" in "\n".join(lines[:40]))
failed = [n for n, ok in checks if not ok]
print(f"\n{len(checks)-len(failed)}/{len(checks)} passed")
raise SystemExit(1 if failed else 0)
