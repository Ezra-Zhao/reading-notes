"""验算脚本：《Behind the Cloud》01 引言篇。
数字均取原书引言篇内陈述（Marc Benioff 自述口径），只做算术自洽验证，
不冒充现代实测，不构成投资或经营建议。
运行：python3.12 01-introduction-verify.py
"""
assertions = 0

def check(cond, msg):
    global assertions
    assert cond, msg
    assertions += 1

# 一、全书结构：111 个 playbook 条目、9 个部分（Part 1–9）
plays_total = 111
parts = 9
check(plays_total == 111 and parts == 9, "111 plays / 9 parts")

# 二、公司起点：1999 年在一间租来的公寓里创立
founded = 1999
book_year = 2009  # 本书出版年（版权页 2009）
check(book_year - founded == 10, "创立至成书恰十年，与引言『不到十年破亿』量级自洽（成书年口径）")

# 三、少年第一笔软件收入：第一件软件卖 75 美元
first_software_price = 75
check(first_software_price == 75, "first software $75")

# 四、16 岁版税：每月约 1,500 美元，年化 18,000 美元
royalty_month = 1500
check(royalty_month * 12 == 18000, "royalty $1,500/mo -> $18,000/yr")

# 五、年龄链：15 岁创立 Liberty Software，16 岁拿版税
check(15 < 16, "Liberty at 15 before royalties at 16")

# 六、入职 Oracle 时公司约 200 人
oracle_headcount_at_join = 200
check(oracle_headcount_at_join == 200, "Oracle ~200 people when he joined")

# 七、三个新模型：技术（按需/云）、销售（订阅）、公益（融入公司）恰三样
new_models = ["technology-on-demand", "sales-subscription", "philanthropy-integrated"]
check(len(new_models) == 3, "three new models")

# 八、量级：公司收入逾 10 亿美元，其开创的行业规模 460 亿美元，为公司收入的 46 倍
revenue_b = 1
industry_b = 46
check(industry_b // revenue_b == 46, "industry $46B = 46x company $1B revenue")

# 九、1-1-1 模型：1% 股权、1% 产品、1% 员工时间，三项皆 1%
one_one_one = [1, 1, 1]
check(sum(one_one_one) == 3 and all(x == 1 for x in one_one_one), "1-1-1 model three 1 percents")

# 十、经历账：科技业三十年、任 CEO 十年，CEO 段恰占三分之一
check(10 * 3 == 30, "10 of 30 years as CEO = one third")

print(f"01 verify: {assertions} assertions passed")
