import sys, os, re, glob, subprocess, json
# usage: build3.py <dir> <name>   -> <name>_raw3.pdf (no footer, no watermark), <name>_meta.json
# env: LIMIT=<bytes> html bigger than this is printed in two halves; MNEMDIR=<dir with mn_<name>.txt files>
d, name = sys.argv[1], sys.argv[2]
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
import pymupdf
def run(*a): return subprocess.run(list(a), capture_output=True, text=True, encoding="utf-8", errors="replace")
names = {"parts17mk": ["17a"], "k17b": ["17b"], "k15": ["15a", "15b"]}.get(d, [d[1:]])
spec = []
for nm in names:
    p = os.path.join("dedup", "dd_%s.txt" % nm)
    if os.path.exists(p): spec.append(open(p, encoding="utf-8-sig").read().strip())
open(name + "_dd.txt", "w", encoding="utf-8").write("\n".join(spec) + "\n")
os.environ["DEDUP"] = os.path.abspath(name + "_dd.txt")
mn = [os.path.abspath(p) for p in sorted(glob.glob(os.path.join("mnem", "out_" + name + "*.txt")))] + [os.path.abspath(p) for p in sorted(glob.glob(os.path.join("mnem", "out2_" + name + "*.txt")))]
os.environ["MNEM"] = os.pathsep.join(mn)
os.environ["INLINE"] = "1"; name = name.replace("_k2", "_kc")
os.environ["DUMPJSON"] = os.path.abspath(name + "_meta.json")
if os.environ.get("DUMPMN"): os.environ["DUMPMN"] = os.path.abspath(os.environ["DUMPMN"])
r = run("python", "build_book_c.py", d, name + "_3.html")
print(r.stdout.strip().replace("\n", " | ") if r.stdout.strip() else r.stderr[-400:])
t = open(name + "_3.html", encoding="utf-8").read()
LIMIT = int(os.environ.get("LIMIT", "1000000"))
parts = []
if len(t.encode("utf-8")) <= LIMIT or "<!--SPLIT-->" not in t:
    parts.append(("", t))
else:
    i = t.index("<!--SPLIT-->")
    styled = t[:t.index("<body>") + 6]
    parts.append(("_q", t[:i] + "</div></body></html>"))
    parts.append(("_a", styled + '<div class="cols">' + t[i:]))
def print_parts(parts, maxwait):
    pdfs = []
    for suf, html_ in parts:
        hp = os.path.join(sp, name + "_3" + suf + ".html")
        open(hp, "w", encoding="utf-8").write(html_)
        out = os.path.join(sp, name + "_3" + suf + ".pdf")
        for tries in range(2):
            r = run("powershell", "-NoProfile", "-File", os.path.join(sp, "printretry.ps1"), "-html", hp, "-out", out, "-tries", "2", "-maxwait", str(maxwait))
            if os.path.exists(out): break
        if not os.path.exists(out): return None
        pdfs.append(out)
    return pdfs
pdfs = print_parts(parts, int(os.environ.get("MAXWAIT", "240")))
if pdfs is None and len(parts) == 1 and "<!--SPLIT-->" in t:
    print("single print failed, splitting")
    i = t.index("<!--SPLIT-->"); styled = t[:t.index("<body>") + 6]
    pdfs = print_parts([("_q", t[:i] + "</div></body></html>"), ("_a", styled + '<div class="cols">' + t[i:])], 240)
if pdfs is None: raise SystemExit("PRINT FAILED " + name)
m = pymupdf.open(pdfs[0])
for p in pdfs[1:]: m.insert_pdf(pymupdf.open(p))
m.save(name + "_raw3.pdf"); print("saved", name + "_raw3.pdf", len(m), "pages", "(split)" if len(pdfs) > 1 else "(single)")



