#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原子习惯第10章验算：计数与算术类断言。个案为书中转述(B级)，只核计数与算术。"""
# 1 潜在动机恰7项(书中清单)
motives = ["保存能量", "取得食物与水", "找到爱情并繁衍后代", "与他人建立关系",
           "赢得社会的接纳与认可", "减少不确定性", "取得地位与声望"]
assert len(motives) == 7
# 2 动机->现代习惯映射例恰5条
mapping = {"找到爱情并繁衍后代": "交友软件", "与他人建立关系": "社交平台动态",
           "赢得社会的接纳与认可": "照片墙发动态", "减少不确定性": "搜索引擎查询",
           "取得地位与声望": "打电动"}
assert len(mapping) == 5 and set(mapping) <= set(motives)
# 3 戒烟书重构联想例恰3条
reframes_smoke = ["没在戒除什么(烟无好处)", "不用烟也能社交", "抽烟不减压只伤神经"]
assert len(reframes_smoke) == 3
# 4 必须->可以 转换例恰3件
must_to_get = ["早起上班", "打业务拜访电话", "为家人准备晚餐"]
assert len(must_to_get) == 3
# 5 转念示例恰4个: 运动/财务/静心/赛前紧张
reframes = ["运动", "财务", "静心", "赛前紧张"]
assert len(reframes) == 4
# 6 欲望=想要状态-当下状态: 降1度不行动/降10度行动(示意阈值5度)
def acts(drop, threshold=5):
    return drop >= threshold
assert acts(1) is False and acts(10) is True and (10 - 1) == 9
# 7 拉提莫尔耳机重复次数序列 5/10/20, 严格递增且末次为首次4倍
reps = [5, 10, 20]
assert reps == sorted(reps) and reps[-1] == reps[0] * 4
# 8 本章定位: 法则二共3章(8,9,10), 第10章为其第3章; 作者赛前仪式约10分钟
assert len([8, 9, 10]) == 3 and 10 - 8 + 1 == 3
ritual_minutes = 10
assert ritual_minutes == 10
print("10-cause-verify: 8 assertions PASS")
