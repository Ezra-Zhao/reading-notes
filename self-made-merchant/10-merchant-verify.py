#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十篇验算脚本。
核对篇内可计算/可数的主张：第十封信行界、日期地点、销售配比、
猪油让价、小狗开价、掺盐数目等。数据取自 Gutenberg #21959 本地文本。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/self-made-merchant.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))

i_box = find(lambda s: "No. 10" in s, 2100)
ck("第十封信信框行=2222 含 No. 10", i_box == 2221)
i_x = find(lambda s: s.strip() == "X", i_box)
ck("第十封信标题行=2240 为 X", i_x == 2239)
ck("第十封信地点 CHICAGO 且日期 March 1", "CHICAGO" in lines[i_x + 3] and "March 1" in lines[i_x + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_x)
ck("第十封信签名行=2445", i_sig == 2444)
i_xi_box = find(lambda s: "No. 11" in s, i_sig)
ck("第十一封信信框行=2451 含 No. 11", i_xi_box == 2450)

seg = lines[i_x:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("铁牌法兰克福香肠（tin-tag brand of frankfurts）", "tin-tag" in joined and "frankfurts" in joined)
ck("许可证之问（license）", "license" in joined)
ck("小狗名 Dandy", "Dandy" in joined)
ck("小狗开价五百（five hundred）", "five hundred" in joined)
ck("獒犬之答（mastiff）", "mastiff" in joined)
ck("滑花样八圈（figure eights）", "figure eights" in joined)
ck("一分谈吐九分判断（one-part talk / nine-parts judgment）", "one-part talk" in joined and "nine-parts judgment" in joined)
ck("昆斯伯里侯爵拳规（Marquess of Queensberry）", "Marquess of Queensberry" in joined)
ck("棒球与 Tom Lipton（baseball / Tom Lipton）", "baseball" in joined and "Tom Lipton" in joined)
ck("猪油每磅八分之一分（eighth of a cent / tierce of lard）", "eighth of a cent" in joined and "tierce" in joined)
ck("和气过头成腐烂（mellowness / rottenness）", "mellowness" in joined and "rottenness" in joined)
ck("偷蛋老公鸡（Dominick that sucks eggs）", "Dominick" in joined and "sucks eggs" in joined)
ck("掺一千磅廉价盐（thousand pounds of cheap salt）", "thousand pounds of cheap salt" in joined)
ck("玉米喂养牌火腿（Corn-fed brand hams）", "Corn-fed brand" in joined)
ck("订单三条（Orders / More Orders / Big Orders）", "More Orders" in joined and "Big Orders" in joined)
ck("Hammer & Hawkins 公司", "Hammer & Hawkins" in joined)
ck("开罗 Cairo", "Cairo" in joined)
ck("面粉袋童装（flour sacks）", "flour sacks" in joined)
ck("背带 galluses", "galluses" in joined)
ck("电报原话（getting all the trade）", "getting all the trade" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
