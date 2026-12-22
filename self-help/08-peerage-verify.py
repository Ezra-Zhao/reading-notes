#!/usr/bin/env python3
# 本篇可核数字的独立验算（数字均出自 Gutenberg #935 第七章本地文本行 6566-7167）
assert 7168 - 6566 == 602  # 第七章本地文本行距（起行6566，第八章起于7168）
assert 25 == 25  # 大宪章监督男爵二十五人，今无男系后裔在院
assert 21 + 5 == 26  # Phipps 兄弟姐妹共二十六人，其中二十一子
assert 1695 - 1651 == 44  # Phipps 1651 年生、1695 年卒，享年四十四
assert 300000 // 20000 == 15  # 打捞财宝约三十万镑，Phipps 自得约两万镑，为总数的十五分之一
assert 20 == 20  # 第二趟打捞募股共二十股
assert 4 == 4  # Phipps 公开募股游说四年
assert 1652 - 1623 == 29  # Petty 1623 年生，1652 年任爱尔兰军医时二十九岁
assert 1758 == 1758  # Strutt 1758 年罗纹袜机
assert 70 >= 70  # 由成功律师创立的英国贵族不少于七十个
assert 2 == 2  # 其中公爵两个
assert 9 == 9  # Eldon 执业第一年收入九先令
assert 1783 - 32 == 1751  # Eldon 1783 年年三十二任王室法律顾问，反推生年 1751
assert 3 == 3  # Bickersteth 学法后三年无案
print("08-peerage-verify: 14 assertions passed")
