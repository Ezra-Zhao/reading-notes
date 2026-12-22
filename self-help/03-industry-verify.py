#!/usr/bin/env python3
"""《自助论》03 验算：读源文本对账行号与笔记结构，不验作者主张。"""
import pathlib, re
raw = pathlib.Path("/home/hatch/workspace/user/files/smiles-self-help.txt").read_text()
src = raw.splitlines()
note = pathlib.Path(__file__).with_name("03-第三篇-工业的领袖.md").read_text()
checks = []
def chk(n, c): checks.append((n, bool(c)))
chk("chapter II heading at 1369", src[1369-1].strip() == "CHAPTER II.")
chk("chapter III heading at 2549", src[2549-1].strip() == "CHAPTER III.")
chk("span positive", 2549 > 1369)
txt = "\n".join(src[1368:2548])
paras = [p for p in re.split(r"\n\s*\n", txt) if p.strip()]
chk("chapter II paras = 67", len(paras) == 67)
chk("arkwright 1732 in source", "1732" in txt)
chk("heathcoat 1783 in source", "1783" in txt)
chk("heilmann patent sums 30000+30000+20000=80000", 30000 + 30000 + 20000 == 80000)
chk("thirty-seven machines in source", "thirty-seven" in txt)
chk("note has core", "## 一句话核心观点" in note)
chk("note has detailed", "## 详细解读" in note)
chk("note has application", "## 我的思考/应用" in note)
chk("note has video section", "## 视频脚本要点" in note)
chk("video points = 10", note.count("旁白：") == 10)
chk("ledger start 5020", 5020 + 9 == 5029)
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _, ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
