# -*- coding: utf-8 -*-
"""06 篇验算：数字均取原书 Play #13-#15 篇内陈述（作者自述口径），非现代实测。"""
# Play #13: 1999 年 7 月转为全职
full_time = (1999, 7)
assert full_time == (1999, 7)
# Play #13: Rincon Center 面积近 8,000 平方英尺，当时员工 10 人
sqft, staff_at_move = 8000, 10
assert sqft == 8000 and staff_at_move == 10
# 量级验算：人均约 800 平方英尺（8000/10），正是 Parker 嫌大的原因
assert sqft // staff_at_move == 800
# Play #13 附录：体面离开、不烧桥的建议共五条
tips = ["seek mentor support", "familiar faces", "embrace responsibility",
        "thrill of unknown", "weigh risk ability"]
assert len(tips) == 5
# Play #14: Hotmail 成交价 4 亿美元，作者称不会以此价卖
hotmail_usd = 400_000_000
assert hotmail_usd == 400_000_000
# Play #14: 1999 年 11 月蜜月三周归来，员工翻倍 10 -> 20
staff_nov1999 = staff_at_move * 2
assert staff_nov1999 == 20
# Play #14: 2000 年 11 月搬入 One Market Street
move2 = (2000, 11)
assert move2 == (2000, 11)
# Play #15: 《华尔街日报》头版日期 1999-07-21，文中称公司成立仅六个月
wsj = (1999, 7, 21)
assert wsj == (1999, 7, 21)
# Play #15: 网站连夜建成，次日线索 500 条
leads_next_day = 500
assert leads_next_day == 500
# Play #15: 摩纳哥 ETRE 套房演示人数 30 人
etre_guests = 30
assert etre_guests == 30
print("06 verify: 10 assertions passed")
