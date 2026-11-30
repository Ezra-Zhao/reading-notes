#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原子习惯附录范本（上）验算：记分卡/执行意向/习惯堆叠/习惯追踪的结构与算术断言。
工具逻辑自写实现并实跑；书中数字（贯彻率1-2倍、示例时长等）只核计数与算术。"""

# 1 范本计数: 本篇拆范本1-4（记分卡/执行意向/习惯堆叠/习惯追踪），范本5习惯契约留下一篇
templates = ["习惯记分卡", "执行意向", "习惯堆叠", "习惯追踪"]
assert len(templates) == 4 and templates[0] == "习惯记分卡" and templates[-1] == "习惯追踪"

# 2 记分卡三类标记: 好=+、坏=-、中性==，共3类且互不重复
marks = {"+": "好习惯", "-": "坏习惯", "=": "不好不坏"}
assert len(marks) == 3 and len(set(marks.values())) == 3

# 3 记分卡按身分投票分类: 强化渴望身分记+、相悖记-、无关记=
def score(votes_for_identity):
    return "+" if votes_for_identity is True else ("-" if votes_for_identity is False else "=")
day = [("起床后整理床铺", True), ("刷牙后滑手机二十分钟", False),
       ("通勤听播客", None), ("睡前读书十分钟", True),
       ("午餐后喝含糖饮料", False), ("晚餐洗碗", None)]
tally = [score(v) for _, v in day]
assert tally.count("+") == 2 and tally.count("-") == 2 and tally.count("=") == 2

# 4 执行意向三示例时长合计: 静心1分钟+读西班牙文20分钟+运动1小时=81分钟
examples_min = [1, 20, 60]
assert sum(examples_min) == 81 and len(examples_min) == 3

# 5 执行意向填空架构三要素齐全才合格: 时间/地点/行为缺一退回模糊计划
def intention_ok(time, place, behavior):
    return all([time, place, behavior])
assert intention_ok("早上7点", "厨房", "静心1分钟")
assert not intention_ok("", "厨房", "静心1分钟") and not intention_ok("早上7点", "", "静心")

# 6 习惯堆叠范本示例计数: 正文未收录示例共10个（动作/事件/状态/收尾检查四类触发）
stack_examples = ["搭捷运后站着不坐", "每年生日捐慈善", "开淋浴后波比跳5下", "躺下后想一件好事",
                  "上车后深呼吸3次", "小提琴课回家后取出琴放架上", "水瓶半空就装满",
                  "关后车厢时查钥匙在手", "有压力时闭眼深呼吸5次", "搭飞机旅行带健康零嘴"]
assert len(stack_examples) == 10 and len(set(stack_examples)) == 10

# 7 习惯追踪连续纪录: 周一/三/五静心，一周3个勾；连续链遇空缺即中断，长度取最长连续段
week = [True, False, True, False, True, False, False]  # 周一至周日
assert sum(week) == 3
def longest_streak(days):
    best = cur = 0
    for d in days:
        cur = cur + 1 if d else 0
        best = max(best, cur)
    return best
assert longest_streak([True, True, True, False, True, True]) == 3
assert longest_streak([True] * 7) == 7 and longest_streak([False] * 7) == 0

# 8 习惯追踪同时用上的法则: 显而易见/有吸引力/令人满足，共3条（范本原文口径）
laws_used = ["使其显而易见", "使其有吸引力", "使其令人满足"]
assert len(laws_used) == 3 and "使其轻而易举" not in laws_used

print("23-templates1-verify: 8 assertions PASS")
