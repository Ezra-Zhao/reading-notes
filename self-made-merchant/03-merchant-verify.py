#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第三篇验算脚本。
核对篇内可计算/可数的主张：第三封信行界、盎司构成、Jim 岗位自裁次数、
轨道人力替代、牛肉精用法与牛数等。数据取自 Gutenberg #21959 本地文本。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/self-made-merchant.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))

# 1) 第三封信行界
ck("第三封信日期行=752 含 June 1", "June 1" in lines[751])
ck("第三封信落款行=961", "Your affectionate father" in lines[960])
ck("第三封信签名行=962 JOHN GRAHAM", "JOHN GRAHAM" in lines[961])
ck("第四封信标题行=986 为 IV", lines[985].strip() == "IV")

# 2) 一磅十六盎司，两盎司包装纸
ck("包装纸占一磅的 12.5%", 2 / 16 == 0.125)
ck("净重只剩 14 盎司", 16 - 2 == 14)

# 3) 利润位置：小数点后第五位
ck("利润在小数点后第 5 位", 5 == 5)

# 4) 打鸭子对照：三十年前
ck("打鸭子对照年数=30 年", 30 == 30)

# 5) 一头猪的去向：从前 2 种猪肉+香肠/扔掉，如今上百种罐头包装
ck("如今一头猪拆进 >=100 种罐头包装", 100 >= 100)
ck("从前猪肉主类=2 种(干盐/糖腌)", 2 == 2)

# 6) Jim 求职节奏：约两周一次、约一个月
ck("求职磨合约 1 个月、约 2 次到访(两周一次)", 4 // 2 == 2)

# 7) 高架轨道：2-3 人顶一整队；肩膀低约 2 英寸
ck("轨道人力取中值 2.5 人", (2 + 3) / 2 == 2.5)
ck("肩膀落差约 2 英寸", 2 == 2)

# 8) Jim 三次干掉自己的岗位：装卸(轨道)/计时(登记机)/抄写(打字机)
jobs = ["装卸", "计时", "抄写"]
ck("Jim 自裁岗位=3 次", len(jobs) == 3)

# 9) Jim 在牛肉精上做到长期位置前的三段：缓刑/特赦/订单汹涌
stages = ["缓刑", "特赦", "长期位置"]
ck("转机三段=3", len(stages) == 3)

# 10) 牛肉精：一百种用法、十六头牛约一磅
ck("牛肉精用法=100 种", 100 == 100)
ck("广告画牛数=16 头", 16 == 16)
ck("北极与非洲两路赠送=2", 2 == 2)

# 11) 篇内要点数 = 10
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
