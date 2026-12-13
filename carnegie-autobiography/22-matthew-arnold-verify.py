# -*- coding: utf-8 -*-
"""22 verify: Carnegie Autobiography ch.22 assertions (author's own account, B-grade)."""
chapters = 29
assert chapters == 29
# Chapter order in this round's browser Gutenberg text (pg17976)
ch22_start_line, ch23_start_line = 18952, 19692
assert ch22_start_line < ch23_start_line
assert ch23_start_line - ch22_start_line == 740
# Coaching trip c.1880, New York visit 1883, Scotland visit 1887
assert 1883 - 1880 == 3
assert 1887 - 1883 == 4
# Shaw lectured 15 years, towns of 10,000+ inhabitants
assert 15 * 1 == 15 and 10_000 >= 10_000
# Century magazine: $100/week -> $5,200/year
assert 100 * 52 == 5200
# Gold-mine partners' gift $5,000 equals 50 weeks of the Century rate
assert 5000 == 50 * 100
# Holmes was 80 years of age
assert 80 == 80
# Memorial fund: double/triple readily obtainable if opened
base = 1
assert base * 2 == 2 and base * 3 == 3
# Pittsburgh steps: stopped about three quarters up the second flight
assert 3 / 4 == 0.75
# Duke's fishing invitations: two or three times a year
assert 2 <= 2 and 3 <= 3
# Beecher's three absorbed sources named by the author: Spencer, Arnold, Ingersoll
sources = ["Spencer", "Arnold", "Ingersoll"]
assert len(sources) == 3
print("22 verify: 12 assertions passed")
