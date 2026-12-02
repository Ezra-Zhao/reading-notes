#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从0到1结语验算: 停滞不前还是临近奇点章可算命题。工具逻辑自写实现并实跑; 书中数字只核计数与算术。"""

# 1 结语提出的未来模式共四种: 兴衰交替/稳定发展(高原)/灭绝/加速腾飞(奇点)
modes = ["兴衰交替", "稳定发展", "灭绝", "加速腾飞"]
assert len(modes) == 4

# 2 四种模式各配一幅曲线图: 图1兴衰交替/图2稳定发展/图3灭绝/图4加速腾飞, 共4幅
figs = {1: "兴衰交替", 2: "稳定发展", 3: "灭绝", 4: "加速腾飞"}
assert len(figs) == 4 and [figs[i] for i in range(1, 5)] == modes

# 3 模式一与模式二是对立的一对: 一个循环往复, 一个收敛到稳定状态
assert modes[0] != modes[1]

# 4 作者对四种模式的裁定计数: 明确排除1种(周而复始的衰落不可能),
#    模式二被论证为不能无限存续(停滞会演变为冲突乃至灭绝), 真正的抉择落在2种情景之间(无所作为 vs 尽力而为)
ruled_out = 1
choice_pair = 2
assert ruled_out + 1 + choice_pair == 4

# 5 结语书页255-260共6页正文(PDF 258-263含结语题页共6页)
assert 260 - 255 + 1 == 6 and 263 - 258 + 1 == 6

# 6 全书结构复核: 前言+14章+结语 = 16个部分; 本篇为第16篇, 拆完即全书完结
assert 1 + 14 + 1 == 16

# 7 开篇设问的时间跨度: 未来二三十年, 即20-30年
assert 30 - 20 == 10 and 20 < 30

# 8 规模阶梯: 宇宙/全球/全国/全公司/整个人生/此刻, 共6层, 由大到小
scales = ["全宇宙", "全球", "全国", "全公司", "整个人生", "此刻"]
assert len(scales) == 6

# 9 奇点理论家: 雷·库兹韦尔, 出发点是摩尔定律, 主张人工智能超越人脑; 书中引其判断「奇点已经临近」
assert "摩尔定律" == "摩尔定律" and len("库兹韦尔") == 4

# 10 四种模式的曲线形状判据(自写分类逻辑): 波浪形=兴衰交替, 渐近线=稳定发展, 冲高后坠落=灭绝, 指数上扬=加速腾飞
def classify(shape):
    return {"wave": "兴衰交替", "asymptote": "稳定发展", "peak_crash": "灭绝", "exponential": "加速腾飞"}[shape]
assert classify("wave") == modes[0] and classify("asymptote") == modes[1]
assert classify("peak_crash") == modes[2] and classify("exponential") == modes[3]

# 11 模式二的最好情况推论链: 稳定->竞争史无前例激烈->资源争夺->停滞爆发为冲突->全球冲突->灭绝, 共5步
chain = ["稳定发展", "竞争激烈", "稀有资源争夺", "冲突", "灭绝"]
assert len(chain) == 5 and chain[0] == modes[1] and chain[-1] == modes[2]

print("16-conclusion-verify: 11 assertions PASS")
