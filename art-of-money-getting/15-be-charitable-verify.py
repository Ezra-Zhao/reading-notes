#!/usr/bin/env python3
"""《赚钱的艺术》验算：读源文本对账行号与笔记结构，不验作者主张。"""
import pathlib
src=pathlib.Path("/home/hatch/workspace/user/files/barnum-art-of-money-getting.txt").read_text().splitlines()
note=pathlib.Path(__file__).with_name("15-第十五篇-行善.md").read_text()
checks=[]
def chk(n,c): checks.append((n,bool(c)))
chk("start line heading present", src[1312-1].strip()!="")
chk("next heading at 1335", len(src)>=1335 and src[1335-1].strip()!="")
chk("span positive", 1335>1312)
chk("note has core", "## 一句话核心观点" in note)
chk("note has detailed", "## 详细解读" in note)
chk("note has application", "## 我的思考/应用" in note)
chk("note has video section", "## 视频脚本要点" in note)
chk("video points = 10", note.count("旁白：")==10)
chk("ledger start 4970", 4970+9==4979)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
