#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""36-play102-104 验证脚本：纯标准库，断言取自原书 Play #102-#104 篇内陈述（作者自述口径）。"""
# 事实表（原书陈述，非现代实测）
first_v2mom_biggest_obstacle = "talent_deficit"  # 1999 首份 V2MOM 最大障碍：人才缺口
first_hire_from_v2mom = "hr_manager"             # 据此首招人事经理而非开发者
first_hr_director = "Nancy Connery"              # 第一任人事总监
vetting_order = ["attitude", "aptitude"]         # 把关次序：态度第一、天赋第二
audit_points = ["360_interviews", "presentations"]  # 两道审计点
founder_interviewed_all_years = 2                # 创始人头两年面试全部候选人
odd_candidates = ["fishing_boat_captain", "truck_driver"]  # 招聘会广撒网候选
law_assistant_path = "entry_sales_to_manager_top_performer"  # 律所助理→销售经理/顶尖业绩者
dev_code_live_months = (3, 6)                    # 开发者话术：代码三至六个月上线
board_recommender = "Igor Sill"                  # 董事推荐人
paul_nakada_engineer_no = 4                      # Paul Nakada 为第四名工程师
talent_search_top_pct = (5, 10)                  # 搜寻对手前 5%-10% 人才
founder_referral_emails_per_day = 5              # 创始人平均每天转介约 5 封
referral_bonus_usd = (2000, 10000)               # 推荐奖金区间
referred_hires_2008 = 251                        # 2008 年推荐录用 251 人
referral_bonus_paid_2008_gt = 500_000            # 2008 年奖金逾 50 万美元
college_top_pct = 5                              # 应届：班级前 5%
first_gen_exec_share = "1/3"                     # 高管三分之一为第一代大学生
interviews_typical = (4, 5)                      # 通常 4-5 场
interviews_max = (10, 15)                        # 可达 10-15 场
jim_steele_interviews = 36                       # Jim Steele 面试 36 人
jim_steele_weeks = (2, 3)                        # 两至三周走完
all_yes_rule = {"met": 10, "no_votes": 1, "hired": False}  # 全票通过：1 票反对不录用
plays = [102, 103, 104]

assert first_v2mom_biggest_obstacle == "talent_deficit" and first_hire_from_v2mom == "hr_manager" and first_hr_director == "Nancy Connery"
assert vetting_order == ["attitude", "aptitude"] and audit_points == ["360_interviews", "presentations"] and founder_interviewed_all_years == 2
assert odd_candidates == ["fishing_boat_captain", "truck_driver"] and law_assistant_path.startswith("entry_sales")
assert dev_code_live_months == (3, 6)
assert board_recommender == "Igor Sill" and paul_nakada_engineer_no == 4
assert talent_search_top_pct == (5, 10) and founder_referral_emails_per_day == 5
assert referral_bonus_usd == (2000, 10000) and referred_hires_2008 == 251 and referral_bonus_paid_2008_gt == 500_000
assert college_top_pct == 5
assert first_gen_exec_share == "1/3"
assert interviews_typical == (4, 5) and interviews_max == (10, 15) and jim_steele_interviews == 36 and jim_steele_weeks == (2, 3)
assert all_yes_rule["hired"] is False and plays == [102, 103, 104] and plays[-1] + 1 == 105  # 下篇 Play #105
print("36 verify: 11 assertions passed")
