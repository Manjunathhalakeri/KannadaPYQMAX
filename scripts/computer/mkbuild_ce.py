import io, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def rd(p): return io.open(p, encoding="utf-8-sig").read()
def wr(p, t): io.open(p, "w", encoding="utf-8", newline="\n").write(t)
t = rd("build3ve.py"); t = t.replace('os.path.join("env", "book_en", ch)', 'os.path.join("comp", "book_en", ch)').replace('"chV%s_ve"', '"chK%s_ce"'); assert "comp" in t and "chK" in t; wr("build3ce.py", t)
t = rd("finish_ve.py")
t = t.replace('"chV%02d_%s" % (n, KS), "Environment_Chapter_%02d.pdf" % n', '"chK%02d_%s" % (n, KS), "Computer_English_Chapter_%02d.pdf" % n').replace('os.environ.get("KEYSUF", "ve")', 'os.environ.get("KEYSUF", "ce")').replace('os.environ.get("NCH", "9")', 'os.environ.get("NCH", "15")')
t = t.replace("<h1>Environment &amp; Ecology</h1>", "<h1>Computer</h1>").replace("Environment and Ecology - chapter-wise", "Computer - chapter-wise")
assert "chK%02d" in t and "<h1>Computer</h1>" in t and 'NCH", "15' in t
wr("finish_ce.py", t); print("ok")
