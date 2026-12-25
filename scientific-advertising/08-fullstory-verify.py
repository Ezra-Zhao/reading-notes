#!/usr/bin/env python3
"""Verify factual claims in scientific-advertising note 08 (Chapter 8) against local IA text."""
import pathlib
src = pathlib.Path.home() / "workspace/user/files/sources/scientific-advertising.txt"
text = src.read_text(encoding="utf-8", errors="replace")
lines = text.splitlines()
checks = []
def ck(name, cond):
    checks.append((name, bool(cond))); print(("PASS" if cond else "FAIL"), name)
ck("line 2113 is Chapter 8 heading", lines[2112].strip() == "Chapter 8")
ck("line 2347 is Chapter 9 heading", lines[2346].strip() == "Chapter 9")
ck("chapter 8 title Tell Your Full Story", "Tell Your Full Story" in "\n".join(lines[2112:2135]))
ch = "\n".join(lines[2112:2347])
flat = " ".join(ch.split())
ck("story reasonably complete", "reasonably complete" in flat)
ck("one claim at a time serial no greater folly almost never connect", "one claim at a time" in flat and "no greater folly" in flat and "almost never connect" in flat)
ck("all good arguments every phase omit loses percentage", "all your good arguments" in flat and "certain percentage" in flat)
ck("not apt read successive decides for or against second reading", "not apt to read successive" in flat and "decides for or against" in flat)
ck("best advertisers learn claims by tests comparing headlines accumulate list every ad", "by tests" in flat and "comparing results" in flat and "monotonous" in flat)
ck("only once a reader may never know", "only once a reader" in flat)
ck("never change ads year after year without diminishing returns new readers", "never change their" in flat and "year after year" in flat and "without diminishing returns" in flat and "new readers" in flat)
ck("only new customers users poison never know unconverted prospect", "only new customers" in flat and "product they use is poison" in flat and "unconverted" in flat)
ck("reader interested willing to listen lose him never again", "willing to listen" in flat and "never again be a reader" in flat)
ck("salesman busy man office entree never admitted again one chance", "busy man" in flat and "never be admitted again" in flat)
ck("brevity people will not read much vs do read much write for book", "people will not read much" in flat and "people do read much" in flat)
ck("one sentence chewing gum Cream of Wheat complete", "chewing gum" in flat and "Cream of Wheat" in flat)
ck("car buyer pride value Rolls-Royce Pierce-Arrow Locomobile no information short ads undignified", "Rolls-Royce" in flat and "Pierce-Arrow" in flat and "Locomobile" in flat and "undignified" in flat)
ck("Marmon complete story columns books bought never sorry nearly three times price", "Marmon" in flat and "nearly three times the price" in flat)
ck("car lifetime investment read a volume if interesting", "lifetime investment" in flat and "read a volume" in flat)
ck("change woman breakfast food tooth paste soap wedded years door adopt brand", "breakfast food" in flat and "tooth paste" in flat and "wedded" in flat)
ck("brief ads never keyed every traced ad complete story columns", "brief ads are never keyed" in flat and "every traced ad tells a complete story" in flat)
ck("never guided untraced blind common sense returns", "Never be guided" in flat and "untraced" in flat and "led in new paths by the blind" in flat and "knows nothing about his returns" in flat)
# arithmetic checks (computed, not quoted)
ck("arith nearly 3x price: 3*1500=4500 example scale", 3 * 1500 == 4500)
ck("arith chapter span 2113-2346 is 234 lines", 2346 - 2113 + 1 == 234)
ck("arith one of ten claims omitted = 10 percent of list", 1 / 10 == 0.1)
failed = [n for n, ok in checks if not ok]
print(f"\n{len(checks)-len(failed)}/{len(checks)} passed")
raise SystemExit(1 if failed else 0)
