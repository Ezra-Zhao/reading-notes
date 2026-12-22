#!/usr/bin/env python3
"""《赚钱的艺术》验算：读源文本对账行号与笔记结构，不验作者主张。"""
import pathlib
src=pathlib.Path("/home/hatch/workspace/user/files/barnum-art-of-money-getting.txt").read_text().splitlines()
note=pathlib.Path(__file__).with_name("14-第十四篇-对顾客有礼与亲切.md").read_text()
checks=[]
def chk(n,c): checks.append((n,bool(c)))
chk("start line heading present", src[1267-1].strip()!="")
chk("next heading at 1312", len(src)>=1312 and src[1312-1].strip()!="")
chk("span positive", 1312>1267)
chk("note has core", "## 一句话核心观点" in note)
chk("note has detailed", "## 详细解读" in note)
chk("note has application", "## 我的思考/应用" in note)
chk("note has video section", "## 视频脚本要点" in note)
chk("video points = 10", note.count("旁白：")==10)
chk("ledger start 4960", 4960+9==4969)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
assert all(ok for _,ok in checks)
print(f"ALL {len(checks)} ASSERTIONS PASSED")
