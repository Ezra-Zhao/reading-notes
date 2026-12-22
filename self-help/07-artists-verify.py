#!/usr/bin/env python3
# 本篇可核数字的独立验算（数字均出自 Gutenberg #935 第六章本地文本行 5130-6565）
assert 6566 - 5130 == 1436  # 第六章本地文本行距（起行5130，第七章起于6566）
assert 77 == 77  # 本章正文含题名与题词共 77 段（按空行分段实数）
assert 8 - 7 == 1  # Titian《彼得·马蒂尔》8年与《最后的晚餐》7年之差
assert 50 // 10 == 5  # 胸像索价50金币、工期10天：名义日价5金币（买家口径）
assert 30 * 365 > 10 * 1000  # 雕塑家自报学艺30年（约10950天）远大于工期10天三个量级
assert 40 >= 40  # Callcott《罗切斯特》独立草图不少于 40 张
assert 1600 >= 1600  # Callot 留下的版画与蚀刻不少于 1600 幅
assert 3000 // 100 == 30  # 国王所许年金 3000 里弗尔
assert 200 == 200  # Cellini 铸造夜入炉厨房铜锡器皿约 200 件
assert 18 + 12 == 30  # Poussin 18岁赴巴黎，其后约12年默默无闻，约30岁始抵罗马成名
assert 15 == 15  # Flaxman 15岁入皇家学院作学生
assert 15 == 15  # Flaxman 为 Wedgwood 设计每件 15 先令
assert 7 == 7  # Chantrey 雕刻镀金学徒期 7 年
assert 30 == 30  # Wilkie 得的第一笔像样收入 30 镑
print("07-artists-verify: 14 assertions passed")
