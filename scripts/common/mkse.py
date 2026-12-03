import io
t = io.open("finish_en_geo.py", encoding="utf-8").read()
reps = [('"chG%02d_%s" % (n, KS), "Geography_Chapter_%02d.pdf"', '"chS%02d_%s" % (n, KS), "Science_Chapter_%02d.pdf"'),
        ('os.environ.get("KEYSUF", "ge")', 'os.environ.get("KEYSUF", "se")'),
        ('os.environ.get("NCH", "25")', 'os.environ.get("NCH", "16")'),
        ('<h1>Geography</h1>', '<h1>General Science</h1>'),
        ('Geography - chapter-wise PYQ, English (colour edition)', 'Science - chapter-wise PYQ, English (colour edition)')]
for a, b in reps:
    assert a in t, a
    t = t.replace(a, b)
io.open("finish_se.py", "w", encoding="utf-8").write(t)
b = io.open("sci/../build3sf.py", encoding="utf-8").read() if False else io.open("build3sf.py", encoding="utf-8").read()
for a, c in [('os.path.join("sci", "book", ch)', 'os.path.join("sci", "book_en", ch)'), ('"chS%s_sf"', '"chS%s_se"'), ('build_book_c.py', 'build_book_en.py')]:
    assert a in b, a
    b = b.replace(a, c)
io.open("build3se.py", "w", encoding="utf-8").write(b)
print("ok")
