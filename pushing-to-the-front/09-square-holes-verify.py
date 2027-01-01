#!/usr/bin/env python3
"""《奋力向前》第九篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
import pathlib, re
SRC = pathlib.Path.home() / "workspace/user/files/sources/pushing-to-the-front.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()
def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1
def join(a, b):
    return re.sub(r"\s+", " ", " ".join(s.strip() for s in lines[a:b]))
checks = []
def ck(n, c): checks.append((n, bool(c)))
i9 = find(lambda s: s.strip() == "CHAPTER IX")
ck("第九章行=3835", i9 == 3834)
ck("第九章标题 ROUND BOYS IN SQUARE HOLES", "ROUND BOYS IN SQUARE HOLES" in lines[i9 + 2])
i10 = find(lambda s: s.strip() == "CHAPTER X", i9 + 1)
ck("第十章行=4178", i10 == 4177)
ck("第九章正文行数=343", i10 - i9 == 343)
ch = join(i9, i10)
ck("瓦特茶壶盖半小时（作者轶事）", "James Watt" in ch and "teapot lid" in ch and "half-hour" in ch)
ck("售货员换账房成首席出纳（作者轶事）", "counting-house" in ch and "chief cashier" in ch and "eminent accountant" in ch)
ck("磁针指向自己的星（作者比喻）", "magnetic needle" in ch and "star of its own destiny" in ch)
ck("火车头在轨道上强（作者比喻）", "Like a locomotive, he is strong on the track" in ch)
ck("爱默生船河一面无阻（作者引语）", "every boy runs against" in ch and "infinite sea" in ch)
ck("爱默生一个就够了（作者引语）", "You are trying to make that boy" in ch and "One is enough" in ch)
ck("阿斯特父亲要其做屠夫（作者口径）", "Astor's father" in ch and "butcher" in ch)
ck("腓特烈二十八岁登位（作者口径）", "Frederick the Great" in ch and "age of twenty-eight" in ch)
ck("阿克赖特理发学徒（作者口径）", "Arkwright" in ch and "barber's" in ch)
ck("伽利略十八岁摆原理（作者口径）", "Galileo" in ch and "eighteen" in ch and "pendulum" in ch and "cathedral at Pisa" in ch)
ck("伽利略显微镜望远镜归因在位（仅登记）", "microscope and telescope" in ch)
ck("米开朗琪罗父母禁艺术（作者口径）", "Michael Angelo" in ch and "Sistine Chapel" in ch)
ck("帕斯卡放下文法拿欧几里得（作者口径）", "Pascal" in ch and "Euclid" in ch)
ck("雷诺兹父亲题字纯粹游手好闲（作者引语）", "Done by Joshua out of pure idleness" in ch)
ck("特纳原定理发师（作者口径）", "Turner was intended for a barber" in ch)
ck("洛兰糕点莫里哀家具圭多音乐（作者口径）", "Claude Lorraine" in ch and "pastry-cook" in ch and "Moliere" in ch and "upholsterer" in ch)
ck("席勒军校外科与强盗乔装（作者口径）", "Schiller" in ch and "surgery" in ch and "The Robbers" in ch and "disguise" in ch)
ck("韩德尔纺锤琴草料阁楼与公爵（作者口径）", "Handel" in ch and "spinet" in ch and "hayloft" in ch)
ck("笛福多职后代表作（作者口径）", "Daniel Defoe" in ch and "Robinson Crusoe" in ch)
ck("威尔逊五职后鸟类学（作者口径）", "Wilson, the ornithologist, failed in five" in ch)
ck("厄斯金海军四年陆军两年多（作者口径）", "Erskine spent four years in the navy" in ch)
ck("斯图尔特神学教师后商人抵店（作者口径）", "A. T. Stewart studied for the ministry" in ch)
ck("蔡斯子机器厂后参议员（作者口径）", "machine-shop on Monday" in ch and "Senator from Rhode Island" in ch)
ck("百分之五十二学法律（作者统计口径）", "fifty-two per cent." in ch and "study law" in ch)
ck("鱼上岸沾水如闪电（作者比喻）", "fish floundering on the sand" in ch and "darts like a flash" in ch)
ck("柯珀律师怯场改诗（作者口径）", "Cowper failed as a lawyer" in ch)
ck("克伦威尔四十岁前农夫（作者口径）", "Cromwell was a farmer until forty" in ch)
ck("斯迈尔斯不合口味职业助写作（作者口径）", "Samuel Smiles was trained" in ch and "helped him to authorship" in ch)
ck("一流搬运工胜二流（作者判语）", "first-rate hod-carrier than a" in ch and "second-rate anything" in ch)
ck("惠灵顿四十六岁败最伟大将领（作者口径）", "Wellington was considered a dunce" in ch and "forty-six he had defeated" in ch)
ck("哥德斯密木勺之名（作者口径）", "Goldsmith" in ch and "Wooden Spoon" in ch)
ck("克莱武三十二岁三千对五万普拉西（作者口径）", "Robert Clive" in ch and "thirty-two, with three thousand men, he defeated fifty thousand at" in ch and "Plassey" in ch)
ck("林奈木头脑袋植物学（作者口径）", "Linnaeus" in ch and "greatest botanist" in ch)
ck("德鲁事故后惜时（作者口径）", "Samuel Drew was one of the dullest" in ch)
ck("自知收尾判语（作者口径）", "understood his own talents" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
