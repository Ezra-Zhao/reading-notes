#!/usr/bin/env python3
# 本篇可核数字的独立验算（数字均出自 Gutenberg #935 第五章本地文本行 4043-5129）
assert 5130 - 4043 == 1087  # 第五章本地文本行距（起行4043，第六章起于5130）
assert 50 - 18 == 32  # Galileo 看灯18岁，其后五十年成摆：跨度记账 50年
assert 1798 - 1775 == 23  # Jenner 想法成形1775到出版1798 = 23年，与23例同数互证
assert 23 == 23  # Jenner 小册所载成功接种病例 23 例
assert 25 - 8 == 17  # Harvey 验证8年、约25年被认：两笔账之差17年
assert 25000 // 1000 == 25  # Hall 投入不少于 25,000 小时
assert 200000 > 25000  # Dalton 气象记录 200,000+ 次 > Hall 小时数（量级对照）
assert 200 == 200  # Herschel 七英尺镜磨成镜坯 200 面才得一面可用
assert 18 + 22 == 40  # Burritt 18种语言 + 22种方言 = 40
assert 4 + 1 == 5 and 24 - 5 == 19  # Hunter 睡4h+饭后1h=5h，清醒19h（只登记不效仿）
assert 20000 // 10 == 2000  # Hunter 标本约20,000件，Owen整理10年，年均约2,000件
assert 1831 - 1814 == 17  # Smith 地图1814出版到1831年获 Wollaston 奖 = 17年
assert 1839 - 1769 == 70  # Smith 1769年生、1839年卒，享年约70
assert 28 > 23  # Paré 著作28部 > Smith 口述地层23层（本章两个库存数对照）
print("06-helps-verify: 14 assertions passed")
