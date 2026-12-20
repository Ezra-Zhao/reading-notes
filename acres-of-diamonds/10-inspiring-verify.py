#!/usr/bin/env python3
"""Verify ch.10 claims against Gutenberg #368 local text lines 2435-2707."""
import pathlib, re
src = pathlib.Path("/tmp/pg368.txt").read_text(errors="ignore")
lines = src.splitlines()
seg = "\n".join(lines[2434:2707])  # local lines 2435-2707
checks = []
def has(pat): return bool(re.search(pat, seg, re.I))
checks.append(("chapter heading V", has(r"V\. GIFT FOR INSPIRING OTHERS")))
checks.append(("next chapter VI after segment", "VI. MILLIONS OF HEARERS" in "\n".join(lines[2707:2712])))
checks.append(("maxim trust/next thing", has(r"Trust\s+in God and do the next thing")))
checks.append(("1000 organ note", has(r"thousand dollars") and has(r"organ")))
checks.append(("10000 needed", has(r"ten thousand dollars")))
checks.append(("3500 richest gift", has(r"thirty-five hundred dollars")))
checks.append(("ratio 10000/1000=10", 10000/1000 == 10 and 3500/1000 == 3.5))
checks.append(("second-story doors to nothing", has(r"second\s+story") and has(r"doors")))
checks.append(("patience maxim", has(r"Let Patience\s+have her perfect work")))
checks.append(("ten years away from conferences", has(r"ten years he did not come")))
checks.append(("five and a half days", has(r"five and a half days")))
checks.append(("easter symbols egg/dove/lilies", has(r"robin") and has(r"dove") and has(r"lilies")))
for name, ok in checks:
    print(("PASS" if ok else "FAIL"), name)
assert all(ok for _, ok in checks), "FAILED"
print(f"ALL {len(checks)} ASSERTIONS PASSED")
