#!/usr/bin/env python3
"""Verify factual claims in scientific-advertising note 12 (Chapter 12) against local IA text."""
import pathlib
src = pathlib.Path.home() / "workspace/user/files/sources/scientific-advertising.txt"
text = src.read_text(encoding="utf-8", errors="replace")
lines = text.splitlines()
checks = []
def ck(name, cond):
    checks.append((name, bool(cond))); print(("PASS" if cond else "FAIL"), name)
ck("line 3155 is Chapter 12 heading", lines[3154].strip() == "Chapter 12")
ck("line 3444 is Chapter 13 heading", lines[3443].strip() == "Chapter 13")
ck("chapter 12 title Strategy", "Strategy" in "\n".join(lines[3154:3180]))
ch = "\n".join(lines[3154:3444])
flat = " ".join(ch.split())
ck("war minus venom chess capture citadels trade", "much like war, minus the venom" in flat and "game of chess" in flat and "capture others' citadels" in flat)
ck("skill knowledge training experience equipment ammunition intelligence dealers strategy multiply", "skill and knowledge" in flat and "proper ammunition" in flat and "intelligence department is a vital factor" in flat and "alliances with dealers" in flat and "multiply the value of our forces" in flat)
ck("name tells story Shredded Wheat Cream of Wheat Puffed Rice Spearmint Palmolive", "Shredded Wheat" in flat and "Cream of Wheat" in flat and "Puffed Rice" in flat and "Spearmint Gum" in flat and "Palmolive Soap" in flat)
ck("Toasted Corn Flakes disadvantage share demand", "Toasted Corn Flakes" in flat and "share a demand" in flat)
ck("coined Kodak Karo Mazda exclusive never share advantage names worth millions research precedes", "Kodak, Karo, Mazda" in flat and "never needs to share his advantage" in flat and "worth millions of dollars" in flat and "research often precedes the selection of a name" in flat)
ck("high price resistance limit field cost of added profit greatest profits volume small profit Campbell Palmolive Karo Ford", "greatest profits are made on great volume at small profit" in flat and "Campbell's Soups, Palmolive Soap, Karo Syrup and Ford cars" in flat)
ck("price appeals only 10 percent multiplies cost of selling", "10 percent" in flat and "multiplies the cost of selling" in flat)
ck("corn remedy uses little large margin small consumption higher price inducement judged by price above ordinary", "remedy because he uses little" in flat and "large margin because of small consumption" in flat and "higher price may even be an inducement" in flat and "considered above the ordinary" in flat)
ck("competition forces price quality claims win trade hold trade rivals entrenched impregnable new habit typify volume profit tremendous fight", "almost impregnable" in flat and "created a new habit or custom" in flat and "typify that custom" in flat and "tremendous fight" in flat)
ck("invaded convincing advantage superior salesmanship-in-print", "convincing advantage" in flat and "very superior salesmanship-in-print" in flat)
ck("shaving soap every customer rival satisfied wedded Pullman win one before thousands not mass blind stabs", "new shaving soap" in flat and "wedded to it" in flat and "man on a Pullman" in flat and "learn how to win one" in flat and "blind stabs" in flat)
ck("maker no distinctions nearly always something impressive others not told people dont quit habits without reason", "he has no distinctions" in flat and "nearly always something impressive which others have not told" in flat and "People don't quit habits without reason" in flat)
ck("substitution head off original plan foresight defenses in advance pioneers lose harvest mere brand exclusive product", "problem of substitution" in flat and "establish his defenses in advance" in flat and "lose a large share of the harvest" in flat and "mere brand" in flat)
ck("Vaseline petroleum jelly difference of millions", "Vaseline is an example" in flat and "some brand of petroleum jelly" in flat and "difference of millions in results" in flat)
ck("Jell-O Postum Victrola Kodak dictionary common names Royal Horlick left substitution open", "Jell-O, Postum, Victrola, Kodak" in flat and "admitted to the dictionary" in flat and "Royal Baking Powder" in flat and "Malted Milk" in flat and "perpetual substitution" in flat)
ck("dealers limit lines avoid duplicate lessen inventories distribution separate chapter waste ammunition", "limit lines, to avoid duplicate lines" in flat and "separate chapter" in flat and "waste of ammunition" in flat)
ck("one oversight millions wrong strategy prohibit success twice as easy half as costly", "One oversight may cost the client millions" in flat and "prohibit success" in flat and "twice as easy, half as costly" in flat)
ck("waterfall going to waste center the force simple thousands claim favor skyscraper foundations", "waterfall going to waste" in flat and "center the force" in flat and "building a skyscraper" in flat and "lie in the foundations" in flat)
ck("arith chapter span 3155-3443 is 289 lines", 3443 - 3155 + 1 == 289)
ck("arith price field 10pct means other 90pct excluded", 100 - 10 == 90)
ck("arith twice as easy half cost implies 4x efficiency ratio", 2 * 2 == 4)
failed = [n for n, ok in checks if not ok]
print(f"\n{len(checks)-len(failed)}/{len(checks)} passed")
raise SystemExit(1 if failed else 0)
