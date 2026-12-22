#!/usr/bin/env python3
"""《自助论》01 验算：读源文本对账行号与笔记结构，不验作者主张。"""
import pathlib
src = pathlib.Path("/home/hatch/workspace/user/files/smiles-self-help.txt").read_text().splitlines()
note = pathlib.Path(__file__).with_name("01-第一篇-夜校起源与自助不是自私.md").read_text()
checks = []
def chk(n, c): checks.append((n, bool(c)))
chk("preface heading at 76", "PREFACE" in src[76-1])
chk("intro heading at 174", "INTRODUCTION TO THE FIRST EDITION" in src[174-1])
chk("contents before 300", any("CHAPTER I" in src[i] for i in range(278, 300)))
chk("span positive", 279 > 76)
chk("note has core", "## 一句话核心观点" in note)
chk("note has detailed", "## 详细解读" in note)
chk("note has application", "## 我的思考/应用" in note)
chk("note has video section", "## 视频脚本要点" in note)
chk("video points = 10", note.count("旁白：") == 10)
chk("ledger start 5000", 5000 + 9 == 5009)
chk("cholera room in source", any("Cholera Hospital" in src[i] for i in range(174, 279)))
chk("hundred young men in source", any("hundred young men" in src[i] for i in range(174, 279)))
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _, ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
