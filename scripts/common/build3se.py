import sys, os, subprocess
# usage: build3ec.py Gxx  -> chExx_ec_raw3.pdf and chExx_ec_meta.json  (Economy chapter, answer + explanation directly below each question)
ch = sys.argv[1]
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
import pymupdf
def run(*a, **k): return subprocess.run(list(a), capture_output=True, text=True, encoding="utf-8", errors="replace", **k)
d = os.path.join("sci", "book_en", ch); name = "chS%s_se" % ch[1:]
os.environ["DEDUP"] = os.path.abspath(os.path.join(d, "dd.txt"))
os.environ["MNEM"] = ""; os.environ["NUMDROP"] = os.path.abspath(os.path.join("sci","fx","drop_%s.txt" % ch))
os.environ["INLINE"] = "1"
os.environ["DUMPJSON"] = os.path.abspath(name + "_meta.json")
r = run("python", "build_book_en.py", d, name + "_3.html")
print(r.stdout.strip().replace("\n", " | ") if r.stdout.strip() else r.stderr[-600:])
hp = os.path.join(sp, name + "_3.html"); out = os.path.join(sp, name + "_3.pdf")
if os.path.exists(out): os.remove(out)
for tries in range(3):
    r = run("powershell", "-NoProfile", "-File", os.path.join(sp, "printretry.ps1"), "-html", hp, "-out", out, "-tries", "2", "-maxwait", os.environ.get("MAXWAIT", "300"))
    if os.path.exists(out): break
if not os.path.exists(out): raise SystemExit("PRINT FAILED " + ch)
m = pymupdf.open(out); m.save(name + "_raw3.pdf"); print("saved", name + "_raw3.pdf", len(m), "pages")

