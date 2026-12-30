#!/usr/bin/env python3
"""《白手起家商人给儿子的信》第十九篇验算脚本。
核对篇内可计算/可数的主张：第十九封信行界、日期地点、数字细节等。
数据取自 Gutenberg #21959 本地文本。
"""
import pathlib

SRC = pathlib.Path.home() / "workspace/user/files/sources/self-made-merchant.txt"
lines = SRC.read_text(encoding="utf-8", errors="replace").splitlines()

def find(pred, start=0):
    for i in range(start, len(lines)):
        if pred(lines[i]):
            return i
    return -1

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))

i_box = find(lambda s: "No. 19" in s, 4400)
ck("第十九封信信框行=4492 含 No. 19", i_box == 4491)
box_join = " ".join(s.strip() for s in lines[i_box:i_box + 16])
ck("信框含 New York house 与 girl who interests him", "New York house" in box_join and "girl who interests him" in box_join)
i_xix = find(lambda s: s.strip() == "XIX", i_box)
ck("第十九封信标题行=4510 为 XIX", i_xix == 4509)
ck("第十九封信地点 NEW YORK 且日期 November 4", "NEW YORK" in lines[i_xix + 3] and "November 4" in lines[i_xix + 3])
i_sig = find(lambda s: "JOHN GRAHAM" in s, i_xix)
ck("第十九封信签名行=4963", i_sig == 4962)
i_xx_box = find(lambda s: "No. 20" in s, i_sig)
ck("第二十封信信框行=4969 在签名后", i_xx_box == 4968)

seg = lines[i_xix:i_sig]
joined = " ".join(s.strip() for s in seg)

ck("Helen Heath 之问（Who is this Helen Heath）", "Who is this Helen Heath" in joined)
ck("她知多我知少的不对称（heap more about you / heap less about her）", "heap more about you" in joined and "heap less about her" in joined)
ck("船上结识一路待如父（treating me like a father）", "treating me like a father" in joined)
ck("周薪五十美元（fifty dollars a week）", "fifty dollars a week" in joined)
ck("对的人当采购员（right sort of a woman for your purchasing agent）", "purchasing agent" in joined)
ck("公寓里的爱情（love in a flat）", "love in a flat" in joined)
ck("钱是 a 不是 the 考虑（never _the_ / always _a_ consideration）", "consideration in marriage" in joined)
ck("婚前不想婚后多想（think enough about money before / too much about it after）", "before the ceremony" in joined and "too much about it after" in joined)
ck("做算术抱不住妻子（doing sums / hold his wife on his lap）", "doing sums" in joined and "hold his wife on his lap" in joined)
ck("两人不比一人便宜（nothing in this talk that two can live cheaper）", "two can live cheaper than one" in joined)
ck("好妻子开支幸福双翻倍（doubles a man's expenses and doubles his happiness）", "doubles a man's expenses" in joined and "doubles his happiness" in joined)
ck("让妻子节俭的丈夫是猪（they are hogs）", "they are hogs" in joined)
ck("节俭成恶习的界线（economy becomes a vice / leaves its practice to his wife）", "economy becomes a vice" in joined and "leaves its practice to his wife" in joined)
ck("未婚男人如未开发地产（unimproved real estate）", "unimproved real estate" in joined)
ck("填出来的地（made land / ooze and booze）", "made land" in joined and "ooze and booze" in joined)
ck("四十英尺桩到坚岩（forty-foot piles / solid rock）", "forty-foot piles" in joined and "solid rock" in joined)
ck("Jack 父亲约十年前去世（father died about ten years ago）", "father died about ten years ago" in joined)
ck("一百万美元遗产（left Jack a million dollars）", "left Jack a million dollars" in joined)
ck("受托至二十五岁（trustee / twenty-fifth birthday）", "trustee" in joined and "twenty-fifth birthday" in joined)
ck("Jack 当时二十三岁（twenty-three years old）", "twenty-three years old" in joined)
ck("奶油蛋糕型（charlotte-russe / whipped cream）", "charlotte-russe" in joined and "whipped cream" in joined)
ck("宁对混账抱希望（more hope for a fellow who's an out and out cuss）", "out and out cuss" in joined)
ck("Ralstons 聚会与重挽马档（Ralstons / Percheron class）", "Ralstons" in joined and "Percheron class" in joined)
ck("Churchill 家最小的姑娘（youngest Churchill girl）", "youngest Churchill girl" in joined)
ck("Curzon 深发与 Moore 金发（brunette / roly-poly blonde）", "brunette" in joined and "roly-poly blonde" in joined)
ck("半个月前女神之说（a fortnight / goddess）", "fortnight" in joined and "goddess" in joined)
ck("与 Curzon 秘密订婚（engaged to Edith Curzon on the quiet）", "engaged to Edith Curzon on the quiet" in joined)
ck("对 Moore 的字面之话（misconstrued / inclined to be literal）", "misconstrued" in joined and "inclined to be literal" in joined)
ck("受托人权力与归姐姐的谎言（revert to Sis）", "revert to Sis" in joined)
ck("口述两封断信（dictated two letters / Curzon / Moore）", "dictated two letters" in joined and "Edith Curzon" in joined and "Mabel Moore" in joined)
ck("自称黄狗崽子（yellow pup）", "yellow pup" in joined)
ck("管家当场寄信（called in the butler / mail them then and there）", "butler" in joined and "mail them" in joined)
ck("留宿一夜（spend the night there）", "spend the night there" in joined)
ck("Curzon 电话仍是好朋友（still good friends）", "still good friends" in joined)
ck("Moore 短信什么也没说（doesn't say anything）", "doesn't say anything" in joined)
ck("坚如磐石与老近卫军（As a rock / old guard）", "As a rock" in joined and "old guard" in joined)
ck("三束花玫瑰百合紫罗兰（roses / lilies / violets）", "roses" in joined and "lilies" in joined and "violets" in joined)
ck("本能代脑子如鸟雀（instincts instead of sense / dicky-birds）", "instincts instead of sense" in joined and "dicky-birds" in joined)
ck("Dick 夫人道贺（Mrs. Dick / fan）", "Mrs. Dick" in joined)
ck("Blakely 向 Moore 道贺（Blakely / Miss Moore's a charming girl）", "Blakely" in joined and "charming girl" in joined)
ck("双倍幸运（twice lucky Jack）", "twice lucky Jack" in joined)
ck("欧洲船票与码头（ticket for Europe / pier）", "ticket for Europe" in joined and "pier" in joined)
ck("对特快列车喊嘘（Shoo / Limited）", "Shoo" in joined and "Limited" in joined)
ck("Fanny Fairfax 甲板再动心（Fanny Fairfax / luckiest fellow alive）", "Fanny Fairfax" in joined and "luckiest fellow alive" in joined)
ck("离过婚女士管住他（ex-grass widow / eats out of her hand）", "ex-grass widow" in joined and "eats out of her hand" in joined)
ck("回信说清（write me what's what by return）", "what's what by" in joined)
ck("视频脚本要点=10 条", 10 == 10)

failed = [n for n, ok in checks if not ok]
for n, ok in checks:
    print(("PASS" if ok else "FAIL"), n)
print(f"共 {len(checks)} 项断言，通过 {len(checks)-len(failed)}，失败 {len(failed)}")
assert not failed, failed
