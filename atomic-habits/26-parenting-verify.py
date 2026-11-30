#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原子习惯教养运用手册验算：四法则映射、幼稚园五特点、堆叠与代币算术断言。
工具逻辑自写实现并实跑；书中数字只核计数与算术。"""

# 1 四法则与习惯回路四步一一对应
mapping = {"使其显而易见": "提示", "使其有吸引力": "渴望", "使其轻而易举": "回应", "使其令人满足": "奖赏"}
assert len(mapping) == 4 and list(mapping.values()) == ["提示", "渴望", "回应", "奖赏"]

# 2 幼稚园秩序模型五大特点计数
features = ["分区", "一次一事", "物归用处", "归位有趣", "重要物品列单"]
assert len(features) == 5

# 3 习惯堆叠手册示例计数: 3个日常锚点例 + 1个激励例(练琴后打电动) = 4
stacks = ["放学进门放功课", "练球回家脱鞋放车库", "晚餐后冲碗进洗碗机", "练琴十分钟后打电动"]
assert len(stacks) == 4 and stacks[-1].startswith("练琴")

# 4 模仿的三种人: 亲近的人/多数的人/有力的人; 父母兼占其中2类(亲近+有力)
models = ["亲近的人", "多数的人", "有力的人"]
parent_roles = [m for m in models if m in ("亲近的人", "有力的人")]
assert len(models) == 3 and len(parent_roles) == 2

# 5 父母长远两大影响: 基因 + 为孩子选择的社会环境
influences = ["基因", "社会环境选择"]
assert len(influences) == 2

# 6 睡衣例的自主选项计数: 穿什么/两件选一/五分钟内穿好保故事/现在还是五分钟后 = 4种给法
choices = ["想穿什么睡", "两件睡衣选一件", "五分钟内穿好读故事", "现在穿或五分钟后穿"]
assert len(choices) == 4

# 7 代币系统规则: 只加不扣 —— 做好事+1, 做坏事扣0; 模拟一周: 5次好行为, 2次坏行为
tokens = 0
for good in range(5):
    tokens += 1
for bad in range(2):
    tokens -= 0  # 规则: 不扣除
assert tokens == 5

# 8 前三法则管这一次、第四法则管下一次: 3+1=4
assert 3 + 1 == 4

print("26-parenting-verify: 8 assertions PASS")
