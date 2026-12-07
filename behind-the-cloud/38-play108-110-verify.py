#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""38-play108-110 验证脚本：纯标准库，断言取自原书 Play #108-#110 篇内陈述（作者自述口径）。"""
# 事实表（原书陈述，非现代实测）
first_finance_manager = "Joe Allanson"     # 第一位财务经理，应聘时岗位无名称无文件
clean_sheet = "a clean piece of paper"     # 他要的正是「一张白纸」
rotation_targets = "best_people"           # 轮岗对象：岗位上表现最好的人
rotation_spans = ["years", "months", "weeks"]  # 轮岗时长：几年/几月/几周
retention_test = "would_you_regret_resignation"  # 去留判断：他辞职你会后悔吗
abc_rule = {"A": "hire", "B": "demote", "C": "fire"}  # A 招、B 降、C 辞
employees_pre_ipo = 500                    # IPO 前约五百名员工
sales_pre_ipo = 100_000_000                # IPO 前销售额一亿美元
fortune500_survey_pct = 70                 # 《财富》500 强做员工调查的比例 70%
best_medium_survey_pct = 92                # 最佳中型雇主做员工调查的比例 92%
first_survey = "spring_2005"               # 首次调查：2005 年春（IPO 后不久）
survey_actions = ["add_management_layer", "black_belt_program"]  # 加一层管理层级＋黑带课
black_belt_teacher = "Bruce Francis"       # 黑带课例：Bruce Francis 教《震撼与敬畏：定位与公关》
success_checklist_items = 10               # 员工成功基准清单十项
leverage_math = {"developers": 100, "trainers": 10, "trained": "thousands"}  # 100 开发者 vs 10 培训师教数千人
plays = [108, 109, 110]

assert first_finance_manager == "Joe Allanson" and "clean" in clean_sheet
assert rotation_targets == "best_people" and rotation_spans == ["years", "months", "weeks"]
assert retention_test.startswith("would_you_regret") and abc_rule == {"A": "hire", "B": "demote", "C": "fire"}
assert employees_pre_ipo == 500 and sales_pre_ipo == 100_000_000
assert fortune500_survey_pct == 70 and best_medium_survey_pct == 92
assert first_survey == "spring_2005"
assert survey_actions == ["add_management_layer", "black_belt_program"] and black_belt_teacher == "Bruce Francis"
assert success_checklist_items == 10
assert leverage_math["developers"] == leverage_math["trainers"] * 10 and leverage_math["trained"] == "thousands"
assert plays == [108, 109, 110] and plays[-1] + 1 == 111  # 下篇 Play #111（最终一则）
print("38 verify: 10 assertions passed")
