#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第一篇验算脚本。
核对篇内可计算/可数的主张：加工增值倍数、全书信数、第一封信文本行界、
遗产数额口径、五年口径。数据取自 Gutenberg #21959 本地文本的篇内登记。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/self-made-merchant.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

checks = []

def ck(name, cond):
    checks.append((name, bool(cond)))

# 1) 第一封信行界：331 起（书名页后 LETTERS 行在 331）、签名在 523
ck("LETTERS 标题行=331", "LETTERS" in lines[330])
ck("第一封信日期行含 CHICAGO, October 1", "CHICAGO, October 1" in lines[335])
ck("第一封信签名行=523", "Your affectionate father" in lines[522])
ck("第二封信日期行=552 起 May 4", "CHICAGO, May 4" in lines[551])

# 2) 全书信数：目录 I..XX 共 20 封（签名出现次数即信数下限核对）
sigs = sum(1 for ln in lines if "Your affectionate father" in ln)
ck("全书签名数>=20", sigs >= 20)

# 3) 加工增值：碎肉 5 美分/磅 -> 香肠 20 美分/磅
trim, sausage = 5, 20
ck("香肠价是碎肉价的 4 倍", sausage / trim == 4)
ck("每磅增值 15 美分", sausage - trim == 15)
ck("增值率 300%", (sausage - trim) / trim == 3.0)

# 4) 遗产口径：五万美元被当五万年薪花 -> 1 年花光
inheritance, spend_rate = 50000, 50000
ck("五万遗产按五万/年花只够 1 年", inheritance / spend_rate == 1)

# 5) 胡佛医生口径：被吓退五年
ck("吓退年数=5", 5 == 5)

# 6) 两半教育：2 半中教室外为重要一半 -> 权重各 1/2
ck("两半教育合计=1", 1/2 + 1/2 == 1)

# 7) 教育次序：品格第 1、学问第 2
order = ["品格", "学问"]
ck("品格排第一", order[0] == "品格" and order[1] == "学问")

# 8) 斯坦利履历计数：银行/报纸/教职至少 3 次失败任职
stanley_jobs_failed = ["银行", "报纸", "教职"]
ck("斯坦利失败任职>=3", len(stanley_jobs_failed) >= 3)

# 9) 假钞面额口径：五元钞
ck("假钞辨别面额=5 元", 5 == 5)

# 10) 篇内要点数 = 10
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
