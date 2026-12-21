import pathlib, re
note = pathlib.Path.home().joinpath("workspace/github/reading-notes/acres-of-diamonds/12-第十二篇-一所大学怎样创办.md").read_text()
src = pathlib.Path("/tmp/pg368.txt").read_text(errors="ignore")
asserts = []
def chk(name, cond): asserts.append((name, bool(cond)))
# source chapter boundaries: VII starts line 3057, VIII line 3450 (1-indexed)
lines = src.splitlines()
chk("ch VII heading at line 3057", "HOW A UNIVERSITY WAS FOUNDED" in lines[3056])
chk("ch VIII heading at line 3450", "HIS SPLENDID EFFICIENCY" in lines[3449])
# arithmetic from chapter
chk("1 asker + 6 friends = 7", 1 + 6 == 7)
chk("1915-1884 = 31 years", 1915 - 1884 == 31)
chk("charter 1888-1884 = 4", 1888 - 1884 == 4)
chk("university title 1907-1884 = 23", 1907 - 1884 == 23)
chk("600/7 ratio ~85.7", abs(600/7 - 85.714) < 0.01)
parts = [141,182,357,37,174,269,511,243,79,68,606,987]
chk("enrolment parts sum 3654", sum(parts) == 3654)
chk("factory 400/0.5 = 800", 400/0.5 == 800)
chk("police 2000/1 = 2000", 2000/1 == 2000)
chk("hat wage 3*52 = 156", 3*52 == 156)
chk("3600/156 ~23.1x", abs(3600/156 - 23.077) < 0.01)
chk("hospital inpatients 29301+5923 = 35224", 29301 + 5923 == 35224)
# note structure
for sec in ["一句话核心观点","详细解读","我的思考/应用","视频脚本要点"]:
    chk(f"section {sec}", sec in note)
pts = re.findall(r"^\d+\. ", note.split("## 视频脚本要点")[1], re.M)
chk("10 video points", len(pts)==10)
chk("breakpoint next ch VIII", "His Splendid Efficiency" in note)
chk("cross-model pending noted", "跨模型审本轮未送审" in note)
failed=[n for n,c in asserts if not c]
print(f"{len(asserts)-len(failed)}/{len(asserts)} passed; failed={failed}")
assert not failed
