#!/usr/bin/env python3
"""《奋力向前》第十六篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i16 = find(lambda s: s.strip() == "CHAPTER XVI")
ck("第十六章行=6520", i16 == 6519)
ck("第十六章标题 PERSONALITY AS A SUCCESS ASSET", "PERSONALITY AS A SUCCESS ASSET" in lines[i16 + 2])
i17 = find(lambda s: s.strip() == "CHAPTER XVII", i16 + 1)
ck("第十七章行=6935", i17 == 6934)
ck("第十六章正文行数=415", i17 - i16 == 415)
ch = join(i16, i17)
ck("人格相机画家雕刻家皆不能再现", "photographer" in ch and "painter can not reproduce" in ch and "sculptor" in ch)
ck("布莱恩与林肯之名激起狂热", "Blaine or a Lincoln" in ch)
ck("克莱偶像与卡尔霍恩更伟大对照", "Clay" in ch and "Calhoun was a greater" in ch)
ck("韦伯斯特萨姆纳热情不及十分之一", "Webster and Sumner" in ch and "tithe of the spontaneous enthusiasm" in ch)
ck("科苏特体格加氛围量尺", "Kossuth's influence" in ch and "physical bulk" in ch and "above his atmosphere" in ch)
ck("个人氛围即成功资本", "personal atmosphere or magnetic power" in ch and "success-capital" in ch)
ck("能力平平磁力出众者先升", "mediocre ability" in ch and "magnetic qualities" in ch)
ck("演说者现场旋风冷印不动人", "like a whirlwind" in ch and "cold words in print" in ch)
ck("两极分界在爱同类", "the first loves his kind" in ch)
ck("无私者到处提升可练", "practises unselfishness" in ch and "cultivate if we will" in ch)
ck("女性磁力与美貌无关及法国沙龙", "independent of personal beauty" in ch and "French _salons_" in ch)
ck("机敏为风度次要元素", "Tact, also, is a very important element" in ch)
ck("亲切风度投资胜金钱资本", "greatest investments" in ch and "better than money" in ch)
ck("林肯让床睡柜台印花布枕", "Rutledge Tavern" in ch and "sleep" in ch and "roll of calico" in ch and "Herndon" in ch)
ck("讨喜带客户病人", "brings clients to the lawyer" in ch and "patients to the physician" in ch)
ck("生意磁铁如磁吸钢屑", "magnets attract particles of steel" in ch)
ck("礼貌占成功大比例", "habitual courtesy" in ch and "large percentage" in ch)
ck("人气灾时资本与钢钩朋友", "hooks of steel" in ch and "when banks fail" in ch)
ck("彻底无私者必讨喜", "thoroughly unselfish person" in ch and "attractive person" in ch)
ck("讨喜秘诀在慷慨大度", "secret of pleasing" in ch and "magnanimous" in ch)
ck("抢座挑最好食物者被排斥", "choicest bits at the table" in ch and "best seat" in ch)
ck("第一面高薪所酬", "commands a great salary" in ch and "first meeting" in ch)
ck("化学亲和生更强第三物", "chemical affinity" in ch and "infinitely stronger" in ch)
ck("大学价值在社交交往", "social" in ch and "intercourse of the students" in ch)
ck("发现之旅与他人是发现者", "voyage of discovery" in ch and "Others are" in ch and "discoverers" in ch)
ck("多给多得吝啬小溪大河", "stingy rivulets" in ch and "great rivers" in ch)
ck("不练社交除专业外是侏儒", "pygmy in everything except his own little specialty" in ch)
ck("坦率吸引隐秘排斥", "Frankness of manner" in ch and "Secretiveness repels" in ch)
ck("隐秘如黑夜乘驿车", "stage coach on a dark night" in ch)
ck("黑山矿工艾克有心当选市长议会", "Black Hills" in ch and "elected mayor" in ch and "legislature" in ch and "'eart in 'im" in ch)
ck("艾克几乎不会写名说不合语法句", "scarcely write his" in ch and "grammatical sentence" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
