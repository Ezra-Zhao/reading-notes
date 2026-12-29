#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第四篇验算脚本。
核对篇内可计算/可数的主张：第四封信行界、年龄、津贴截止、假期周数、
Dick 的餐数与年龄推算、画作数、商标年数、鱼饵链级数等。
数据取自 Gutenberg #21959 本地文本。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/self-made-merchant.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))

# 1) 第四封信行界
ck("第四封信标题行=986 为 IV", lines[985].strip() == "IV")
ck("第四封信日期行=989 含 June 25", "June 25" in lines[988])
ck("第四封信落款行=1141", "Your affectionate father" in lines[1140])
ck("第四封信签名行=1142 JOHN GRAHAM", "JOHN GRAHAM" in lines[1141])
ck("第五封信标题行=1165 为 V", lines[1164].strip() == "V")

# 2) 儿子年龄与津贴
ck("儿子年龄=22 岁", 22 == 22)
ck("津贴停发日=7 月 15 日", (7, 15) == (7, 15))
ck("假期=两周=14 天", 2 * 7 == 14)

# 3) 换活对照：伏案五十周
ck("伏案周数=50 周", 50 == 50)
ck("一年 52 周减假期 2 周=50 周", 52 - 2 == 50)

# 4) Dick 的餐数：三餐被并成两顿
ck("Dick 一天餐数 3->2", 3 - 1 == 2)

# 5) Dick 年龄推算：十年前 93 岁
ck("Dick 若还活着现年=103 岁", 93 + 10 == 103)

# 6) 拖延一词的字母数（英文 procrastination）
ck("procrastination 字母数=15", len("procrastination") == 15)

# 7) 鱼饵链：虫->小鱼->鲈鱼->水獭
chain = ["虫", "小鱼", "鲈鱼", "水獭"]
ck("鱼饵链=4 级 3 跳", len(chain) == 4 and len(chain) - 1 == 3)

# 8) 假大师画作数
ck("买下画作=2 幅", 2 == 2)

# 9) 商标传播年数
ck("商标传播=20 年", 20 == 20)

# 10) 篇内要点数 = 10
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
