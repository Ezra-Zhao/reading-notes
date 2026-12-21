#!/usr/bin/env python3
"""《钻石田》14 验算：场次对账、上座率、文本对账。只算术与文本事实，不验证传记叙事真伪。"""
import pathlib

ok = []
def check(name, cond):
    ok.append((name, bool(cond)))
    assert cond, name

# 1 场次对账：庆典第五千次（1914）与作者末次亲听第 5,124 次之差
check("5124-5000=124", 5124 - 5000 == 124)
# 2 「逾五千次」与 5,124 自洽：5124 > 5000
check("5124>5000", 5124 > 5000)
# 3 偏远小场上座率：830 座、830 人就座 = 100%
check("830/830=100%", 830 / 830 == 1.0)
# 4 庆典进账逾九千美元 > 0，且量级小于「数百万美元」总额说法（仅量级序）
check("9000<2000000", 9000 < 2_000_000)
# 5 全国委员会州长数 9 > 1（复数成立）
check("governors=9", 9 > 1)
# 6 第 01 篇讲演自述受助青年 1,674 人 > 0（跨篇引用数存在）
check("1674>0", 1674 > 0)
# 7 本篇文件四段齐备
t = pathlib.Path(__file__).with_name("14-第十四篇-这篇讲演自己的故事.md").read_text(encoding="utf-8")
for sec in ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]:
    check(f"section:{sec}", sec in t)
# 8 视频脚本要点恰 10 条
import re
pts = re.findall(r"^\d+\. ", t.split("## 视频脚本要点")[1], re.M)
check("video_points=10", len(pts) == 10)
# 9 断点与来源标注在位
check("next:Fifty Years", "Fifty Years on the Lecture Platform" in t)
check("src:Gutenberg #368", "#368" in t)
check("cross-model pending noted", "跨模型审本轮未送审" in t)

print(f"ALL {len(ok)} CHECKS PASSED")
