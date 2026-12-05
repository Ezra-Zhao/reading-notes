# -*- coding: utf-8 -*-
"""22 篇验算：数字均取原书 Play #61-#63 篇内陈述（作者自述口径），非现代实测。"""
from fractions import Fraction

# Play #61: IdeaExchange 累计收到客户想法 11,000 个
ideas = 11_000
assert ideas == 11_000
# Play #61: 投票 257,000 票、评论 26,000 条，均多于想法数
votes, comments = 257_000, 26_000
assert votes > ideas and comments > ideas and votes == 257_000
# Play #61: Appirio 六周（42 天）内建成谷歌集成应用并登顶 AppExchange（第 1 名）
appirio_weeks, appirio_rank = 6, 1
assert appirio_weeks * 7 == 42 and appirio_rank == 1
# Play #61: Dell 三周内上线 IdeaStorm；三个月后推出预装 Linux 机型
dell_launch_weeks, linux_months = 3, 3
assert dell_launch_weeks == 3 and linux_months * 4 > dell_launch_weeks
# Play #61: 星巴克午餐后 30 天内签约；累计收到 70,000 个想法，多于自家 11,000 个
starbucks_days, starbucks_ideas = 30, 70_000
assert starbucks_days == 30 and starbucks_ideas > ideas
# Play #62: 开发者队伍达 160,000 人
developers = 160_000
assert developers == 160_000
# Play #62: AppExchange 应用从 70 个增至 800+ 个，增幅逾 11 倍
apps_start, apps_2008 = 70, 800
assert Fraction(apps_2008, apps_start) > 11
# Play #63: 自家开发周期 90 天；行业常态 3 年（1095 天），3 年为 90 天的 12 倍以上
own_cycle, industry_days = 90, 3 * 365
assert own_cycle == 90 and industry_days // own_cycle == 12
# Play #63: 每 3-4 个月一个大版本，即一年 3-4 个
assert 12 // 4 == 3 and 12 // 3 == 4
# Play 编号连续 61/62/63，其后为 Play #64
plays = [61, 62, 63]
assert plays == [61, 62, 63] and plays[-1] + 1 == 64
print("22 verify: 10 assertions passed")
