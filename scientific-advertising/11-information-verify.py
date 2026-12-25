#!/usr/bin/env python3
"""Verify factual claims in scientific-advertising note 11 (Chapter 11) against local IA text."""
import pathlib
src = pathlib.Path.home() / "workspace/user/files/sources/scientific-advertising.txt"
text = src.read_text(encoding="utf-8", errors="replace")
lines = text.splitlines()
checks = []
def ck(name, cond):
    checks.append((name, bool(cond))); print(("PASS" if cond else "FAIL"), name)
ck("line 2907 is Chapter 11 heading", lines[2906].strip() == "Chapter 11")
ck("line 3155 is Chapter 12 heading", lines[3154].strip() == "Chapter 12")
ck("chapter 11 title Information", "Information" in "\n".join(lines[2906:2930]))
ch = "\n".join(lines[2906:3155])
flat = " ".join(ch.split())
ck("full information subject library books every line weeks reading", "full information on his subject" in flat and "library of an advertising agency" in flat and "read for weeks" in flat)
ck("few facts keystone of success", "few facts to use" in flat and "keystone of success" in flat)
ck("coffee reading thousand keynote caffeine two hours tasteless odorless near-beer", "out of a thousand" in flat and "two hours after drinking" in flat and "tasteless and odorless" in flat and "near-beer" in flat)
ck("tooth paste volumes dry as dust millions sensation", "dry as dust" in flat and "make millions" in flat and "sensations of advertising" in flat)
ck("genius art taking pains midnight oil", "Genius is the art of taking pains" in flat and "midnight oil" in flat)
ck("130 men weeks interview all classes consumers", "130 men were employed for weeks to interview all classes of consumers" in flat)
ck("letters 12000 physicians questionnaires tens of thousands", "12,000 physicians" in flat and "tens of thousands" in flat)
ck("25000-a-year man acetylene farm to farm tractor", "$25,000-a-year man" in flat and "acetylene gas" in flat and "farm to farm" in flat and "tractor" in flat)
ck("shaving cream one thousand men most desired", "one thousand men were asked" in flat and "most desired in a shaving soap" in flat)
ck("pork beans canvass 4 percent canned 96 baked home buy my brand", "4 percent" in flat and "baked their beans at home" in flat and "Buy my brand" in flat)
ck("problem win away home-baked without knowledge failed great success", "win the people away from home-baked beans" in flat and "must have failed" in flat and "great success" in flat)
ck("dealers canvass rivals literature claims exact information clipping bureaus comments desk", "not only of homes, but of dealers" in flat and "exact information on all that our rivals are doing" in flat and "Clipping bureaus" in flat and "goes to this man" in flat)
ck("total expenditure user spends a year total consumption overspend percentage readers farms cities waste circulation", "total expenditure" in flat and "what a user spends a year" in flat and "total consumption" in flat and "overspend" in flat and "percentage of readers" in flat and "farms and in cities" in flat and "waste circulation" in flat)
ck("chemists prove disprove doubtful claims boomerang bar mediums maker wrong years", "prove or disprove doubtful claims" in flat and "boomerang" in flat and "bar our ads from good mediums" in flat and "maker proves wrong" in flat)
ck("drink laboratory 425 calories per pint six eggs impression", "425 calories per pint" in flat and "six eggs" in flat)
ck("censor appointed authority passes every advertisement wrong inferences", "censor is appointed" in flat and "draw wrong inferences" in flat and "passes on every advertisement" in flat)
ck("weeks work single ad simple reams data volumes months research lazy mans field", "Weeks of work sometimes" in flat and "reams of data" in flat and "months of research" in flat and "lazy mans field" in flat)
ck("arith chapter span 2907-3154 is 248 lines", 3154 - 2907 + 1 == 248)
ck("arith canned 4pct home-baked 96pct sums 100", 4 + 96 == 100)
ck("arith home-baked to canned ratio 24x", 96 // 4 == 24)
ck("arith 425 calories over 6 eggs approx 70.8 per egg", round(425 / 6, 1) == 70.8)
ck("arith keynote hit rate 1 of 1000 is 0.1pct", 1 / 1000 == 0.001)
failed = [n for n, ok in checks if not ok]
print(f"\n{len(checks)-len(failed)}/{len(checks)} passed")
raise SystemExit(1 if failed else 0)
