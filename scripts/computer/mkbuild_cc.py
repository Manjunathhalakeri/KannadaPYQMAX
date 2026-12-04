import io, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def rd(p): return io.open(p, encoding="utf-8-sig").read()
def wr(p, t): io.open(p, "w", encoding="utf-8", newline="\n").write(t)
t = rd("build3vc.py"); t = t.replace('os.path.join("env", "book", ch)', 'os.path.join("comp", "book", ch)').replace('"chV%s_vc"', '"chK%s_cc"'); assert "comp" in t and "chK" in t; wr("build3cc.py", t)
t = rd("finish_vc.py")
t = t.replace('"chV%02d_%s" % (n, KS), "Environment_Chapter_%02d.pdf" % n', '"chK%02d_%s" % (n, KS), "Computer_Chapter_%02d.pdf" % n').replace('os.environ.get("KEYSUF", "vc")', 'os.environ.get("KEYSUF", "cc")').replace('os.environ.get("NCH", "9")', 'os.environ.get("NCH", "15")')
t = t.replace("ಪರಿಸರ ಮತ್ತು ಪರಿಸರ ವಿಜ್ಞಾನ (Environment & Ecology)", "ಕಂಪ್ಯೂಟರ್ (Computer)").replace("Environment and Ecology - chapter-wise", "Computer - chapter-wise")
assert "chK%02d" in t and "ಕಂಪ್ಯೂಟರ್ (Computer)" in t and "NCH\", \"15" in t
wr("finish_cc.py", t)
print("ok")
