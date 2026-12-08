#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12 第十一章验证脚本：纯标准库，断言取自原书第十一章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
from decimal import Decimal

cut = {"per_car": 80, "cars": 500000}
price = {"p440": 440, "p360": 360, "buyers_440": 500000, "buyers_360": 800000}
refund = {"per_buyer": 50}
cash = {"reserve_min": 50000000}
prod = {"cars_per_day": 4000}
fire = {"stock_days_low": 7, "stock_days_high": 8, "ship_delay_low": 10, "ship_delay_high": 15,
        "would_hold": 20, "back_in_days": 20, "work_low_h": 24, "work_high_h": 48}
lathe = {"count": 100000, "dollars": 100000}
rate = {"pct": 7}

# 一、每车降价 80 美元 × 500,000 辆 = 40,000,000 美元（原书所记静态算法）
assert cut["per_car"] * cut["cars"] == 40000000
# 二、440 -> 360 恰降 80 美元，与上一问同一笔降价
assert price["p440"] - price["p360"] == cut["per_car"]
# 三、440 档约 500,000 买家 -> 360 档约 800,000 买家，增 300,000，即增 60%
assert price["buyers_360"] - price["buyers_440"] == 300000
assert Decimal(price["buyers_360"]) / Decimal(price["buyers_440"]) == Decimal("1.6")
# 四、360 为 440 的约 81.8%（降幅约 18.2%）
r = Decimal(price["p360"]) / Decimal(price["p440"]) * 100
assert Decimal("81.8") < r < Decimal("81.9")
# 五、某年自愿退还每位购车者 50 美元，恰为 80 美元降价的 62.5%
assert Decimal(refund["per_buyer"]) / Decimal(cut["per_car"]) == Decimal("0.625")
# 六、现金储备逾 5,000 万美元，为 4,000 万美元静态降价账的 1.25 倍
assert Decimal(cash["reserve_min"]) / Decimal(40000000) == Decimal("1.25")
# 七、日产零件供 4,000 辆车，一个月（30 天）即 120,000 辆份
assert prod["cars_per_day"] * 30 == 120000
# 八、Diamond 火灾：备货 7–8 天 < 停发 10–15 天 < 无备货将停 20 天，链条单调
assert fire["stock_days_low"] < fire["stock_days_high"] < fire["ship_delay_low"] < fire["ship_delay_high"] < fire["would_hold"]
# 九、供应商 20 天恢复供货，与「无备货将停 20 天」同为 20 天
assert fire["back_in_days"] == fire["would_hold"] == 20
# 十、抢工连续工作 24–48 小时，高值恰为低值两倍
assert fire["work_high_h"] == fire["work_low_h"] * 2
# 十一、借 100,000 台车床与借 100,000 美元在原书类比中同额（钱只是机器的一部分）
assert lathe["count"] == lathe["dollars"] == 100000
# 十二、本章为第十一章，全书十九章，其后尚有八章；新资本利率原书举例为 7%
assert 19 - 11 == 8 and rate["pct"] == 7
print("12 verify: 12 assertions passed")
