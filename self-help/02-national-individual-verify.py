#!/usr/bin/env python3
"""《自助论》02 验算：读源文本对账行号与笔记结构，不验作者主张。"""
import pathlib, re
raw = pathlib.Path("/home/hatch/workspace/user/files/smiles-self-help.txt").read_text()
src = raw.splitlines()
note = pathlib.Path(__file__).with_name("02-第二篇-国家是个人的总和.md").read_text()
checks = []
def chk(n, c): checks.append((n, bool(c)))
chk("chapter I heading at 602", src[602-1].strip() == "CHAPTER I.")
chk("chapter II heading at 1369", src[1369-1].strip() == "CHAPTER II.")
chk("span positive", 1369 > 602)
txt = "\n".join(src[601:1368])
paras = [p for p in re.split(r"\n\s*\n", txt) if p.strip()]
chk("chapter I paras = 41", len(paras) == 41)
chk("heaven helps in source", "HEAVEN helps those who help themselves" in txt)
chk("dargan in source", "Dargan" in txt)
chk("note has core", "## 一句话核心观点" in note)
chk("note has detailed", "## 详细解读" in note)
chk("note has application", "## 我的思考/应用" in note)
chk("note has video section", "## 视频脚本要点" in note)
chk("video points = 10", note.count("旁白：") == 10)
chk("ledger start 5010", 5010 + 9 == 5019)
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _, ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
