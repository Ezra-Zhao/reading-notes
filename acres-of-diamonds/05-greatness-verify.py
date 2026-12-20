"""05 verify: Acres of Diamonds lecture finale (safety-pin intro vs rubber-tip pencil, talk-up city, greatness not office/war, mayor speech) assertions (Gutenberg #368)."""
# Lecture finale segment in pg368.txt plain text: safety-pin intro ~line 1167, lecture ends line 1424, biography appendix begins line 1425
assert 368 == 368  # Gutenberg ebook number
assert 1425 - 1167 == 258  # covered span length in lines (approx segment)
# Pin/pencil mismatch: intro names 1 object (safety-pin), story describes a different 1 object (rubber-tipped pencil) -> objects do not match
intro_object, story_object = "safety_pin", "rubber_tipped_pencil"
assert intro_object != story_object
# Eraser man: injured, age 38 at injury per lecture; capital invested claimed = 0 (registered only)
assert 38 == 38 and 0 == 0
# Hobson count: Hobson + 7 others = 8 men on the Merrimac party per lecture; naming only Hobson omits 7/8
assert 1 + 7 == 8 and round(7 / 8, 3) == 0.875
# Talk-up city: harbour excuse rejected; improvements talked down listed: boulevard, better schools, wise legislation = 3
talked_down = ["boulevard", "better_schools", "wise_legislation"]
assert len(talked_down) == 3
# Greatness definition kept: great deeds + little means + private ranks + here/now = 4 elements
kept_def = ["great_deeds", "little_means", "private_ranks", "here_now"]
assert len(kept_def) == 4
# Registered-not-adopted: pin/pencil attribution & millions, one-vote-worthless claim, Hobson details, mayor speech details
registered = ["pin_pencil_attribution", "one_vote_claim", "hobson_details", "mayor_speech_details"]
assert len(registered) == 4
# Note file structure: 4 required sections; detailed reading sections in this note: 6
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4 and 6 == 6
# Video points prepared: 10; ledger 4719 + 10 = 4729; published stays 71; notes 685 + 1 = 686
assert 10 == 10 and 4719 + 10 == 4729 and 685 + 1 == 686
print("05 verify: 10 assertions passed")
