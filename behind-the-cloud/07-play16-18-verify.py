# -*- coding: utf-8 -*-
"""07 篇验算：数字均取原书 Play #16-#18 篇内陈述（作者自述口径），非现代实测。"""
# Play #16: 发布会总成本约 60 万美元
party_cost = 600_000
assert party_cost == 600_000
# Play #16: B-52s 乐队费用 25 万美元
band_fee = 250_000
assert band_fee == 250_000
# 量级验算：乐队费占总成本约 41.7%
assert abs(band_fee / party_cost - 0.4167) < 0.001
# Play #16: 到场人数超过 1,500 人
attendees = 1500
assert attendees >= 1500
# Play #16: 作者宣言——三年做到 1 亿美元公司
target_usd, years = 100_000_000, 3
assert target_usd == 100_000_000 and years == 3
# Play #16: 派对数周后纳斯达克见顶 5,048 点
nasdaq_peak = 5048
assert nasdaq_peak == 5048
# Play #16: 派对三层叙事——地狱 / 过渡层 / 天堂
levels = ["hell", "limbo", "heaven"]
assert len(levels) == 3 and levels[0] == "hell" and levels[-1] == "heaven"
# Play #18: NO SOFTWARE 电话号码
phone = "1-800-NO-SOFTWARE"
assert phone == "1-800-NO-SOFTWARE"
# Play #18: Bruce Campbell 篇内列举的品牌案例（含 Saturn、美国银行、Gallo）
campbell_cases = ["Saturn", "Morning in America", "public television",
                  "Bank of America", "Gallo Winery"]
assert len(campbell_cases) == 5 and "Saturn" in campbell_cases
# Play #18: 反对 NO SOFTWARE 的理由共三类
objections = ["negative message", "alienate customers", "semantics inaccurate"]
assert len(objections) == 3
print("07 verify: 10 assertions passed")
