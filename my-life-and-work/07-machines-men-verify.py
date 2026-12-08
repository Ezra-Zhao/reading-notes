#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""07 第六章验证脚本：纯标准库，断言取自原书第六章篇内陈述（作者 1922 年自述口径，非现代实测）。"""
from decimal import Decimal

chain = {"links": ["副领班", "领班", "部门主管", "助理总监"], "weeks": 6, "paper_lb": 1}
rating = {"parts": 10000, "hands": 50}
willing = {"higher_pct": 5, "straw_boss_pct": 25}
cent = {"saving_per_part_cents": 1, "annual_dollars": 12000, "precision_cent": Decimal("0.001"), "payback_months": 3}
conveyor = {"saved_men": 70}
deburr = {"old_men": 17, "new_men": 4}
rod = {"annual_saving_dollars": 500000}
gear = {"scrap_old_pct": 12, "scrap_new_pct": 1, "old_ops": 4}
cam = {"men_1918": 37, "men_1921": 8, "year_1918": 1918, "year_1921": 1921, "experiment_years": 1}
tool = {"cuts_min": 4, "cuts_max": 5}
success = {"experiment_success_pct": 90}
bottom = {"examples": ["机工", "模型匠", "清扫工"], "assistants": 6}

# 一、传话链四级中转；约六周、约一磅
assert len(chain["links"]) == 4 and chain["weeks"] == 6 and chain["paper_lb"] == 1
# 二、评分＝产出÷人手（示例 10000÷50＝200）
assert rating["parts"] // rating["hands"] == 200
# 三、意愿：25% 为 5% 的五倍
assert willing["straw_boss_pct"] == willing["higher_pct"] * 5
# 四、一分钱账：12000 美元 ÷ 1 美分 ＝ 1,200,000 件年量；反乘自洽
implied = cent["annual_dollars"] * 100 // cent["saving_per_part_cents"]
assert implied == 1200000 and implied * cent["saving_per_part_cents"] // 100 == cent["annual_dollars"]
# 五、精度千分之一美分＝十万分之一美元；回本三月＝一年四分之一
assert cent["precision_cent"] / 100 == Decimal("0.00001")
assert cent["payback_months"] * 4 == 12
# 六、传送带省 70 人
assert conveyor["saved_men"] == 70
# 七、去毛刺 17→4，减幅逾 76%
assert (deburr["old_men"] - deburr["new_men"]) / deburr["old_men"] > 0.76
# 八、焊接杆年省约 50 万美元 ≈ 一分钱账的 41.7 倍
assert abs(rod["annual_saving_dollars"] / cent["annual_dollars"] - 41.67) < 0.01
# 九、废料 12%→1%：降 11 个百分点、相对降幅逾 90%；旧法四道工序
assert gear["scrap_old_pct"] - gear["scrap_new_pct"] == 11
assert (gear["scrap_old_pct"] - gear["scrap_new_pct"]) / gear["scrap_old_pct"] > 0.9
assert gear["old_ops"] == 4
# 十、凸轮轴 37→8：减 29 人、减幅约 78%；1918→1921 三年、试验约一年
assert cam["men_1918"] - cam["men_1921"] == 29
assert 0.78 < (cam["men_1918"] - cam["men_1921"]) / cam["men_1918"] < 0.79
assert cam["year_1921"] - cam["year_1918"] == 3 and cam["experiment_years"] == 1
# 十一、刀具旧寿命四至五刀区间；实验成功约 90%
assert tool["cuts_min"] == 4 and tool["cuts_max"] == 5 and tool["cuts_min"] < tool["cuts_max"]
assert success["experiment_success_pct"] == 90
# 十二、从底层起三例；助理约半打＝6
assert len(bottom["examples"]) == 3 and bottom["assistants"] == 6
print("07 verify: 12 assertions passed")
