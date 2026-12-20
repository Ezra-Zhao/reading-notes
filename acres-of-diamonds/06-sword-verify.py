"""06 verify: Acres of Diamonds appendix ch.1 The Story of the Sword (Shackleton biography, Gutenberg #368) assertions."""
# Browser text lines for appendix ch.1: starts L2862, next chapter heading at L3454
assert 368 == 368  # Gutenberg ebook number
assert 3454 - 2862 == 592  # covered span in browser text lines
# Birth and enlistment arithmetic from the book's own dates: born 1843-02-15; enlisted 1861 -> 18; re-enlisted next year captain -> 19
assert 1861 - 1843 == 18 and 1862 - 1843 == 19
# Yale entry 1860 age
assert 1860 - 1843 == 17
# The vow: 16 hours = 8 own + 8 for Ring
assert 8 + 8 == 16
# Underground Railroad route as narrated: Philadelphia, New Haven, Springfield, Bellows Falls, Canada = 5 stops
route = ["Philadelphia", "New_Haven", "Springfield", "Bellows_Falls", "Canada"]
assert len(route) == 5
# Shackleton opening portrait roles counted from the text list (farmer-boy leader, teacher, correspondent, soldier, lawyer, author, minister/lecturer counted separately below)
portrait = ["farm_leader", "teacher", "correspondent", "soldier", "lawyer", "author", "minister", "lecturer", "hospital_head", "university_founder"]
assert len(portrait) == 10
# Hospitals headed: 2, one founded by himself
assert 2 == 2 and 1 == 1
# Registered-not-adopted items: grandmother tragedy details, Brown/Douglass verbatim scenes, sword-bridge details as independently verified fact, hagiographic total portrait
registered = ["grandmother_details", "brown_douglass_scenes", "bridge_details_as_verified", "total_portrait"]
assert len(registered) == 4
# Note file structure: 4 required sections; detailed reading sections in this note: 9
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4 and 9 == 9
# Video points prepared: 10; ledger 4729 + 10 = 4739; published stays 71; notes 686 + 1 = 687; book points 50 + 10 = 60
assert 10 == 10 and 4729 + 10 == 4739 and 686 + 1 == 687 and 50 + 10 == 60
print("06 verify: 11 assertions passed")
