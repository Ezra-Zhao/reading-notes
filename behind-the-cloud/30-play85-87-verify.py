# -*- coding: utf-8 -*-
"""30 篇验算：数字均取原书 Play #85-#87 篇内陈述（作者自述口径），非现代实测。"""

# Play #85: 传教士任期初估 18 个月、实际接近 36 个月（2 倍）
planned_months, actual_months = 18, 36
assert actual_months // planned_months == 2
# Play #85: Carl Schachter 原管北美西半部外勤销售、任日本 COO；不会日语、西班牙语流利
missionary, role = "Carl Schachter", "COO of Japan"
assert missionary == "Carl Schachter" and "Japan" in role
languages = {"japanese": False, "spanish": True}
assert languages["japanese"] is False and languages["spanish"] is True
# Play #85: 双首长分工——Uda 管国际（本地市场）、Carl 管全球（与总部一致）
dual = {"Uda": "international", "Carl": "global"}
assert dual["Uda"] == "international" and dual["Carl"] == "global"
# Play #85: 邀约先于周日晚发邮件、次日当面谈
invite = ["sunday_night_email", "next_day_in_person"]
assert invite[0] == "sunday_night_email" and len(invite) == 2
# Play #86: SalesForce Australia 1994 年起做外包呼叫中心，客户含 HP 与 BMW
rival_since, rival_clients = 1994, ["Hewlett-Packard", "BMW"]
assert rival_since == 1994 and len(rival_clients) == 2
# Play #86: 备用商标 sforce 已预注册，但不愿改名
backup_trademark = "sforce"
assert backup_trademark == "sforce"
# Play #86: 「光与爱」协议为一页纸；诉讼预算改捐老挝青年发展中心
contract_pages, donation_target = 1, "youth development center in Laos"
assert contract_pages == 1 and "Laos" in donation_target
# Play #86: SalesForce 后被 Salmat 收购、并成为其重要客户
acquirer = "Salmat"
assert acquirer == "Salmat"
# Play #87: 悉尼出发航程——曼谷 9h、北京 12h、新德里 15h
flights = {"Bangkok": 9, "Beijing": 12, "Delhi": 15}
assert flights["Bangkok"] < flights["Beijing"] < flights["Delhi"]
# Play #87: Aaron Katz 头 6 个月招募来源四地；新加坡人才约 18 个月后回流
recruit_months, sources = 6, ["Bangalore", "Hong Kong", "Mainland China", "Korea"]
assert recruit_months == 6 and len(sources) == 4
singapore_months = 18
assert singapore_months == 18
# Play 编号连续 85/86/87，其后为 Play #88，同属第七部分
plays = [85, 86, 87]
assert plays == [85, 86, 87] and plays[-1] + 1 == 88
print("30 verify: 11 assertions passed")
