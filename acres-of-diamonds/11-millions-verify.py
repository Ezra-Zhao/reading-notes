import pathlib, re
note = pathlib.Path.home().joinpath("workspace/github/reading-notes/acres-of-diamonds/11-第十一篇-百万听众.md").read_text()
asserts = []
def chk(name, cond): asserts.append((name, bool(cond)))
# arithmetic from chapter
chk("8M+5M=13M", 8_000_000 + 5_000_000 == 13_000_000)
# itinerary counts as transcribed from chapter table
june = ["Ackley","Waterloo","Decorah","Waukon*","Red Wing","River Falls","Northfield"]
july = ["Faribault","Spring Valley","Blue Earth","Fairmount*","Lake Crystal","Redwood Falls","Willmer","Dawson","Redfield","Huron","Brookings*","Pipestone","Hawarden","Canton","Cherokee","Pocahontas","Glidden","Boone*","Dexter","Indianola","Corydon","Essex","Sidney","Falls City","Hiawatha*","Frankfort","Greenleaf","Osborne","Stockton","Phillipsburg","Mankato"]
aug = ["Westfield","Galston","Port Alleghany","Wellsville","Bath","Bath*","Penn Yan","Athens","Owego","Patchogue","Port Jervis","Honesdale","Honesdale*","Carbondale","Montrose","Tunkhannock","Nanticoke","Stroudsburg","Newton","Newton*","Hackettstown","New Hope","Doylestown","Phoenixville","Kennett","Oxford","Oxford*"]
chk("june 7", len(june)==7)
chk("july 31", len(july)==31)
chk("aug listed 27", len(aug)==27)
chk("total 65", len(june)+len(july)+len(aug)==65)
stars = [x for x in june+july+aug if x.endswith("*")]
chk("starred sundays 9", len(stars)==9)
import datetime
days = (datetime.date(1915,8,29)-datetime.date(1915,6,24)).days+1
chk("jun24-aug29 inclusive 67 days", days==67)
chk("1915-06-27 was Sunday", datetime.date(1915,6,27).weekday()==6)
# note structure
for sec in ["一句话核心观点","详细解读","我的思考/应用","视频脚本要点"]:
    chk(f"section {sec}", sec in note)
pts = re.findall(r"^\d+\. ", note.split("## 视频脚本要点")[1], re.M)
chk("10 video points", len(pts)==10)
chk("breakpoint next ch VII", "How a University Was Founded" in note)
chk("cross-model pending noted", "跨模型审本轮未送审" in note)
failed=[n for n,c in asserts if not c]
print(f"{len(asserts)-len(failed)}/{len(asserts)} passed; failed={failed}")
assert not failed
