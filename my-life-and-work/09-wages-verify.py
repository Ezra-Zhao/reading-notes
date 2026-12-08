#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""09 第八章验证脚本：纯标准库，断言取自原书第八章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
from decimal import Decimal

business = {"income": 100000, "demanded": 150000}
prices = {"wheat_low": Decimal("1"), "wheat_high": Decimal("2.50"), "eggs_low": 12, "eggs_high": 90}
sharing_1909 = {"total": 80000, "y1": Decimal("5"), "y2": Decimal("7.5"), "y3": Decimal("10")}
hours = {"before": 9, "after": 8, "week": 48}
ex1 = {"wage_c": Decimal("34"), "profit_c": Decimal("28.5")}
ex2 = {"wage_c": Decimal("54"), "profit_c": Decimal("21")}
qualify = {"start": 60, "m6": 78, "y1": 87, "fail_1p5y_under_pct": Decimal("1")}
turnover = {"force_1914": 14000, "hires_rate_1914": 53000, "hires_1915": 6508, "hypothetical_now": 200000}
misc = {"bonus_year": 10000000, "investigators": 50, "classes": 3, "min_now": 6, "min_1914": 5, "doubled_share": Decimal("0.5")}

# 一、生意上限：想分 150,000 而收入只有 100,000，缺口 50,000、倍数 1.5
assert business["demanded"] - business["income"] == 50000
assert Decimal(business["demanded"]) / Decimal(business["income"]) == Decimal("1.5")
# 二、同等体力消耗下物价倍数：小麦 2.50/1=2.5 倍；鸡蛋 90/12=7.5 倍
assert prices["wheat_high"] / prices["wheat_low"] == Decimal("2.5")
assert Decimal(prices["eggs_high"]) / Decimal(prices["eggs_low"]) == Decimal("7.5")
# 三、1909 年按年资分红：5% < 7.5% < 10%，三年档是一年档两倍
assert sharing_1909["y1"] < sharing_1909["y2"] < sharing_1909["y3"]
assert sharing_1909["y3"] / sharing_1909["y1"] == 2
# 四、1914 年工时：日 9→8 小时，周 48 小时 = 6 天 × 8 小时
assert hours["before"] - hours["after"] == 1 and hours["week"] == 6 * hours["after"]
# 五、例一：(34+28.5) 美分/时 × 8 时 = 500 美分 = 5 美元/日
assert (ex1["wage_c"] + ex1["profit_c"]) * hours["after"] == 500
# 六、例二：(54+21) 美分/时 × 8 时 = 600 美分 = 6 美元/日
assert (ex2["wage_c"] + ex2["profit_c"]) * hours["after"] == 600
# 七、逆向倾斜：低时薪者分红率更高（28.5>21），且占其工资比例也更高
assert ex1["profit_c"] > ex2["profit_c"]
assert ex1["profit_c"] / ex1["wage_c"] > ex2["profit_c"] / ex2["wage_c"]
# 八、达标率单调上升 60<78<87；一年半后未达标不足 1%，即达标逾 99%
assert qualify["start"] < qualify["m6"] < qualify["y1"] < 100
# 原文：一年半后未达标者「不足百分之一」，故达标率 > 99%（上界登记）
assert Decimal(100) - qualify["fail_1p5y_under_pct"] == 99
# 九、1914 年为维持 14,000 人须年雇约 53,000 人，周转倍数约 3.79
assert abs(turnover["hires_rate_1914"] / turnover["force_1914"] - 3.786) < 0.001
# 十、1915 年实雇 6,508 人，仅约 1914 年雇佣速率的 12.3%
assert abs(turnover["hires_1915"] / turnover["hires_rate_1914"] - 0.123) < 0.001
# 十一、按旧周转率折算现规模须年雇近 200,000 人，远高于 1914 年的 53,000
assert turnover["hypothetical_now"] > turnover["hires_rate_1914"] * 3
# 十二、奖金旧制年约一千万美元；调查员约 50 人；参与分三类；现最低 6 美元为 1914 年 5 美元的 1.2 倍；约半数人工资翻倍
assert misc["bonus_year"] == 10000000 and misc["investigators"] == 50 and misc["classes"] == 3
assert Decimal(misc["min_now"]) / Decimal(misc["min_1914"]) == Decimal("1.2")
assert misc["doubled_share"] == Decimal("0.5")
print("09 verify: 12 assertions passed")
