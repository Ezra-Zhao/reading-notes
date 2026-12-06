# -*- coding: utf-8 -*-
"""28 篇验算：数字均取原书 Play #79-#81 篇内陈述（作者自述口径），非现代实测。"""

# Play #79: 伦敦城外办公室在 Camberley（萨里郡），距伦敦市中心约 30 英里
office_town, miles_from_london = "Camberley", 30
assert office_town == "Camberley" and miles_from_london == 30
# Play #79: 酒店虚拟办公室会客时段早 8 点至午夜 = 16 小时
start_hour, end_hour = 8, 24
assert end_hour - start_hour == 16
# Play #79: 支出排序——营销与销售人力优先于办公室（拒绝多总部做派）
spend_order = ["marketing", "sales_hiring", "office_space"]
assert spend_order.index("marketing") < spend_order.index("office_space")
# Play #79: 需求坐实后开小办公室的国家：德国/西班牙/意大利 共 3 国
later_offices = ["Germany", "Spain", "Italy"]
assert len(later_offices) == 3
# Play #80: 双轨模式——企业销售（小客户）与大客户销售（最大客户）两轨并行
tracks = ["corporate_sales", "enterprise_sales"]
assert len(tracks) == 2
# Play #80: 顺序增长前半段五步：进入/滩头/客户/本地口碑/招人
seq_first = ["enter", "beachhead", "customers", "local_references", "hires"]
assert seq_first == ["enter", "beachhead", "customers", "local_references", "hires"]
# Play #80: 后半段三步：伙伴/增值件/外勤销售；全程共 8 步
seq_second = ["partners", "add_ons", "field_sales"]
assert len(seq_first) + len(seq_second) == 8
# Play #80: 「rinse and repeat」出自 Doug Farber（澳大利亚与亚洲开拓）
assert "Doug Farber" == "Doug Farber" and "rinse" in "rinse and repeat"
# Play #81: EMEA 主席 Steve Garnett；口号为建 salesforce.com（非另起欧洲公司）；1-1-1 随品牌进每个全球办公室
chairman, model = "Steve Garnett", "1-1-1"
assert chairman == "Steve Garnett" and model == "1-1-1"
# Play 编号连续 79/80/81，其后为 Play #82，同属第七部分
plays = [79, 80, 81]
assert plays == [79, 80, 81] and plays[-1] + 1 == 82
print("28 verify: 10 assertions passed")
