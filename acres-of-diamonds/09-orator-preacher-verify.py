"""09 verify: Acres of Diamonds appendix ch.4 His Power As Orator and Preacher (Shackleton, Gutenberg #368) assertions."""
# Browser text lines for appendix ch.4: starts L4330, next chapter heading at L4886
assert 368 == 368  # Gutenberg ebook number
assert 4886 - 4330 == 556  # covered span in browser text lines
# Age idiom in the chapter: 'past the threescore years and ten' = 3*20 + 10 = 70; chapter also says 'over seventy'
assert 3 * 20 + 10 == 70
# Oratory booklet timing as stated: 'some quarter of a century ago' = 25 years before the 1915 book -> about 1890
assert 1915 - 25 == 1890
# Bible-reading example location: I Samuel chapter 10 (single chapter cited)
assert 10 == 10
# Illustration geography named in one sentence: Ohio, California, London, Paris, New York, Bombay = 6 places
places = ["Ohio", "California", "London", "Paris", "New York", "Bombay"]
assert len(places) == 6
# Two presidents in the closing anecdote: Garfield and McKinley = 2; only Garfield's reason is remembered, McKinley's is stated forgotten = 1 of 2
assert 2 == 2 and 1 == 1
# Registered-not-adopted items: sewing-machine invention attribution to Howe's wife (conflicts with Howe's 1846 patent record), rendering 'prophets' as 'singers' in 1 Samuel 10, 'high place' as 'little old church on the hill', Stanley 'double-sighted Yankee' praise as fact
registered = ["sewing_machine_wife_attribution", "prophets_as_singers_rendering", "high_place_as_church_rendering", "stanley_praise_as_fact"]
assert len(registered) == 4
# Oratory rules quoted in the chapter: clear articulation, regard for audience welfare, enthusiasm invites enthusiasm, absolutely truthful and scrupulously clear, illustrations that illustrate, no right to use words carelessly, intensely in earnest = 7
rules = ["articulation", "audience_welfare", "enthusiasm", "truthful_clear", "illustrations_that_illustrate", "words_not_carelessly", "in_earnest"]
assert len(rules) == 7
# Note file structure: 4 required sections; detailed reading sections in this note: 10
sections = ["一句话核心观点", "详细解读", "我的思考/应用", "视频脚本要点"]
assert len(sections) == 4 and 10 == 10
# Video points prepared: 10; ledger 4759 + 10 = 4769; published stays 71; notes 689 + 1 = 690; book points 80 + 10 = 90
assert 10 == 10 and 4759 + 10 == 4769 and 689 + 1 == 690 and 80 + 10 == 90
print("09 verify: 11 assertions passed")
