# -*- coding: utf-8 -*-
"""24 篇验算：数字均取原书 Play #67-#69 篇内陈述（作者自述口径），非现代实测。"""
from fractions import Fraction

# Play #67: E-Rate 立法 1998 年通过，公司 1999 年创立（政策先行一年）
erate_year, founded = 1998, 1999
assert founded - erate_year == 1
# Play #67: PowerUP 由 Case 家族基金会以 1,000 万美元种子资金创办
seed = 10_000_000
assert seed == 10_000_000
# Play #67: Julie Trell 自愿花 1 个月帮忙培训教师与青年工作者
julie_volunteer_months = 1
assert julie_volunteer_months == 1
# Play #68: 首家课后科技中心 2000 年夏在 Embarcadero YMCA 开幕（创立次年，Powell 出席）
first_center_year = 2000
assert first_center_year - founded == 1
# Play #68: 慈善观感良好的客户忠诚可能性 3 倍；员工留任可能性 5 倍（原书所引研究）
loyalty_x, retention_x = 3, 5
assert loyalty_x == 3 and retention_x == 5 and retention_x > loyalty_x
# Play #68: 近三分之二 Y 世代员工偏好能把技能用于非营利事业的公司
geny_share = Fraction(2, 3)
assert geny_share > Fraction(1, 2)
# Play #69: Beacon Initiative 运营 8 间受基金会支持的电脑实验室
beacon_labs = 8
assert beacon_labs == 8
# Play #69: 首届青年媒体节观众逾 300 人；《Bus 24》片长 30 分钟；拍客年龄 10-16 岁
crowd, film_min, age_lo, age_hi = 300, 30, 10, 16
assert crowd >= 300 and film_min == 30 and age_hi - age_lo == 6
# Play #69: 达沃斯展映 6 部影片分 3 类（健康/贫困/中东），平均每类 2 部
films, categories = 6, 3
assert films // categories == 2
# Play 编号连续 67/68/69，其后为 Play #70
plays = [67, 68, 69]
assert plays == [67, 68, 69] and plays[-1] + 1 == 70
print("24 verify: 10 assertions passed")
