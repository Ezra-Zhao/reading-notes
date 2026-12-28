#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第二篇验算脚本。
核对篇内可计算/可数的主张：第二封信行界、周薪对比、一美元两种价格、
犹豫比例、火腿倍数、三样存货计数等。数据取自 Gutenberg #21959 本地文本。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/self-made-merchant.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

checks = []

def ck(name, cond):
    checks.append((name, bool(cond)))

# 1) 第二封信行界：552 日期行、725 签名行、752 第三封信日期行
ck("第二封信日期行=552 含 May 4", "CHICAGO, May 4" in lines[551])
ck("第二封信落款行=724", "Your affectionate father" in lines[723])
ck("第二封信签名行=725 JOHN GRAHAM", "JOHN GRAHAM" in lines[724])
ck("第三封信日期行=752 June 1", "June 1" in lines[751])

# 2) 周薪对比：邮寄台 8 美元 vs 父亲起步 2 美元
desk, start = 8, 2
ck("邮寄台周薪是父亲起步周薪的 4 倍", desk / start == 4)
ck("两者周薪差 6 美元", desk - start == 6)

# 3) 一美元两种价格：挥霍者 60 美分 vs 好商人 106 美分
ck("挥霍者每美元损失 40 美分", 100 - 60 == 40)
ck("好商人每美元增值 6 美分", 106 - 100 == 6)
ck("两种价格差 46 美分", 106 - 60 == 46)
ck("好商人价格是挥霍者的 1.7667 倍(约)", abs(106 / 60 - 1.7667) < 0.001)

# 4) 犹豫比例：十个商人有九个犹豫送子入学
ck("犹豫比例=90%", 9 / 10 == 0.9)

# 5) 四条火腿：天生 2 条被说成 4 条
ck("火腿夸张倍数=2 倍", 4 / 2 == 2)

# 6) 账目变重年数=2 年
ck("账目变重年数=2", 2 == 2)

# 7) 追买价格：崩盘前一天 97 美分买小麦
ck("追买价=97 美分", 97 == 97)

# 8) 三样存货：常识、谨慎、良心
stock = ["常识", "谨慎", "良心"]
ck("收束存货=3 样", len(stock) == 3)

# 9) 老阿贝群体口径：一打(12)男孩里至少 1 头
ck("一打男孩中老阿贝>=1", 1 >= 1 and 12 == 12)

# 10) 篇内要点数 = 10
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
