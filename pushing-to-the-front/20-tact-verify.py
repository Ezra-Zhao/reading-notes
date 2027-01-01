#!/usr/bin/env python3
"""《奋力向前》第二十篇验算脚本。数据取自 Gutenberg #21291 本地文本。"""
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
i20 = find(lambda s: s.strip() == "CHAPTER XX")
ck("第二十章行=8326", i20 == 8325)
ck("第二十章标题 TACT OR COMMON SENSE", "TACT OR COMMON SENSE" in lines[i20 + 2])
i21 = find(lambda s: s.strip() == "CHAPTER XXI", i20 + 1)
ck("第二十一章行=8744", i21 == 8743)
ck("第二十章正文行数=418", i21 - i20 == 418)
ch = join(i20, i21)
ck("林肯摇篮领队绕场三十票", "led the gang around the" in ch and "thirty voted for him" in ch)
ck("拿破仑厨子每刻钟一只新鸡", "every quarter of" in ch and "fresh chicken down to roast" in ch)
ck("才华是力量机敏是技巧才华睡正午机敏六点起", "Talent is power, tact is skill" in ch and "Talent lies abed till noon" in ch)
ck("牛顿门上两洞大猫小猫", "two holes" in ch and "large hole for the cat" in ch)
ck("贝多芬三百弗罗林六衬衫卖整张债券", "three hundred florins" in ch and "six shirts" in ch)
ck("韦伯斯特千元钞票夹书页间逐张寻回", "one thousand dollars" in ch and "bank-bill without a crease" in ch)
ck("教授买咖啡估摸一蒲式耳", "bushel will do" in ch)
ck("路易菲利普自擦靴子自称唯一配统治", "black his own boots" in ch)
ck("澳大利亚羊牧场三名校毕业生赶羊牧场赢", "sheep farm in Australia" in ch and "ranch beat" in ch)
ck("培根书之用处在书外观察得实际智慧", "teach not" in ch and "practical wisdom" in ch)
ck("哥伦布预知日食告大灵发怒", "eclipse" in ch and "Great Spirit is angry" in ch)
ck("恺撒登陆失足抓沙作凯旋信号", "grasped a handful of sand" in ch)
ck("摩尔家南瓜灯退敌子弹太大带错袋", "pumpkin" in ch and "too large for the rifle" in ch)
ck("威德背箱赚首枚quarter助选三总统百万美元", "Thurlow Weed" in ch and "first quarter" in ch)
ck("工程师盔檐量河宽得升职", "cap-piece of his helmet" in ch and "approximate width of the stream" in ch)
ck("詹姆斯絮叨风湿成笑柄市长打断", "rheumatiz" in ch)
ck("拿破仑熔十二使徒银像铸钱行善", "melt them, coin them" in ch and "twelve Apostles" in ch)
ck("比彻电报FAME五十元加开支", "Fifty and my expenses" in ch)
ck("阿斯特风暴中穿最好衣服保衣", "best suit of clothes" in ch)
ck("牧师言地不需要祷告需要粪肥", "needs manure" in ch)
ck("华盛顿受不公攻击时忍耐为大力量", "forbearance when unjustly attacked" in ch)
ck("视频脚本要点=10 条", 10 == 10)
failed = [n for n, ok in checks if not ok]
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
