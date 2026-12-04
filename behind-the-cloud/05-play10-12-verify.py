# -*- coding: utf-8 -*-
"""05 篇验算：数字均取原书 Play #10-#12 篇内陈述（作者自述口径），非现代实测。"""
# Play #11: 导师 Larry Ellison 种子投资 200 万美元
seed_usd = 2_000_000
assert seed_usd == 2_000_000
# Play #11: 约定从甲骨文最多带走三人
max_from_oracle = 3
assert max_from_oracle == 3
# Play #12: 亲手挑的三人
picks = ["Nancy Connery", "Jim Cavalieri", "Mitch Wallace"]
assert len(picks) == 3 and len(set(picks)) == 3
# Play #11: 自掏腰包自筹九十天后获停薪留职建议
self_financed_days = 90
assert self_financed_days == 90
# Play #11: 与导师在甲骨文共事十三年
years_together = 13
assert years_together == 13
# Play #11: 导师身份十多年（>=10），与十三年共事相容
mentor_years_floor = 10
assert years_together >= mentor_years_floor
# Play #12 附录: Larry 打法清单七条
playbook = ["vision", "passion", "act confident", "think as you want it",
            "don't let others sway you", "see future in present",
            "don't give others your power"]
assert len(playbook) == 7
# Play #12: 空间分工两层（楼上开发者 / 楼下 talkers）
floors = {"upstairs": "developers", "downstairs": "talkers"}
assert len(floors) == 2 and floors["upstairs"] != floors["downstairs"]
# Play #12: 三人职能互不重复（招聘人事 / 硬件基础设施 / 应用与公益）
roles = ["recruiting & HR", "hardware infrastructure", "applications & philanthropy"]
assert len(set(roles)) == 3
# 量级验算：200 万美元 / 3 个名额 ≈ 66.67 万美元每名额
assert round(seed_usd / max_from_oracle / 10_000) == 67  # 约 67 万美元/名额（万元取整）
print("05 verify: 10 assertions passed")
