import pathlib, re
note = pathlib.Path.home().joinpath("workspace/github/reading-notes/acres-of-diamonds/13-第十三篇-惊人的效率.md").read_text()
asserts = []
def chk(name, cond): asserts.append((name, bool(cond)))
# arithmetic from chapter (browser-read Gutenberg #368 lines L6916-L7459)
chk("sunday span 22.5-7 = 15.5h", 22.5 - 7 == 15.5)
chk("morning study 1.5+1.25 = 2.75h", 1.5 + 1.25 == 2.75)
chk("rest 15min = 0.25h", 15/60 == 0.25)
chk("sleep window 7-1 <= 6h", 7 - 1 == 6)
chk("pond area 0.75*0.5 = 0.375 sq mi", abs(0.75*0.5 - 0.375) < 1e-9)
chk("sermon count both registers kept", "两篇讲道" in note and "三篇讲道" in note)
chk("900 handshakes registered", "九百" in note)
chk("defalcation 65000 registered", "六万五千美元" in note)
chk("200 miles registered", "二百英里" in note)
# note structure
for sec in ["一句话核心观点","详细解读","我的思考/应用","视频脚本要点"]:
    chk(f"section {sec}", sec in note)
pts = re.findall(r"^\d+\. ", note.split("## 视频脚本要点")[1], re.M)
chk("10 video points", len(pts)==10)
chk("breakpoint next ch IX", "Acres of Diamonds" in note and "第九章" in note)
chk("cross-model pending noted", "跨模型审本轮未送审" in note)
chk("health red line noted", "不许照此办理" in note or "不可移植" in note)
failed=[n for n,c in asserts if not c]
print(f"{len(asserts)-len(failed)}/{len(asserts)} passed; failed={failed}")
assert not failed
