import io, re
def rd(p): return io.open(p, encoding="utf-8-sig").read()
def wr(p, t): io.open(p, "w", encoding="utf-8", newline="\n").write(t)
# chapter builders
t = rd("build3sc.py"); t = t.replace('os.path.join("sci", "book", ch)', 'os.path.join("env", "book", ch)').replace('"chS%s_sc"', '"chV%s_vc"'); assert "env" in t and "chV" in t; wr("build3vc.py", t)
t = rd("build3se.py"); t = t.replace('os.path.join("sci", "book_en", ch)', 'os.path.join("env", "book_en", ch)').replace('"chS%s_se"', '"chV%s_ve"')
t = re.sub(r'os.environ\["NUMDROP"\][^\n]*\n', '', t) ; assert "env" in t; wr("build3ve.py", t)
print([l for l in t.split("\n") if "NUMDROP" in l])
# finishers
t = rd("finish_sc.py")
t = t.replace('"chS%02d_%s" % (n, KS), "Science_Chapter_%02d.pdf" % n', '"chV%02d_%s" % (n, KS), "Environment_Chapter_%02d.pdf" % n').replace('os.environ.get("KEYSUF", "sc")', 'os.environ.get("KEYSUF", "vc")').replace('os.environ.get("NCH", "16")', 'os.environ.get("NCH", "9")')
t = t.replace("ವಿಜ್ಞಾನ (Science)", "ಪರಿಸರ ಮತ್ತು ಪರಿಸರ ವಿಜ್ಞಾನ (Environment & Ecology)").replace("Science - chapter-wise PYQ", "Environment and Ecology - chapter-wise PYQ")
t = t.replace('if "ಮಾದರಿ" in t: return MODEL', 'if "ಮಾದರಿ" in t or t == "Model": return MODEL')
assert "chV%02d" in t; wr("finish_vc.py", t)
t = rd("finish_se.py")
t = t.replace('"chS%02d_%s" % (n, KS), "Science_Chapter_%02d.pdf" % n', '"chV%02d_%s" % (n, KS), "Environment_Chapter_%02d.pdf" % n').replace('os.environ.get("KEYSUF", "se")', 'os.environ.get("KEYSUF", "ve")').replace('os.environ.get("NCH", "16")', 'os.environ.get("NCH", "9")')
t = t.replace("<h1>General Science</h1>", "<h1>Environment &amp; Ecology</h1>").replace("Science - chapter-wise PYQ", "Environment and Ecology - chapter-wise PYQ")
assert "chV%02d" in t; wr("finish_ve.py", t)
print("ok")
