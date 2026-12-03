import sys, os, re, glob, subprocess
# usage: build2.py <dir> <name>   -> <name>_raw.pdf (no number, no watermark), <name>_final.pdf
d, name = sys.argv[1], sys.argv[2]
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
import pymupdf
def run(*a): return subprocess.run(list(a), capture_output=True, text=True, encoding="utf-8", errors="replace")
if glob.glob(os.path.join(d, "src_*.txt")):
    r = run("python", "-I", "conv.py", d); 
names = {"parts17mk": ["17a"], "k17b": ["17b"], "k15": ["15a", "15b"]}.get(d, [d[1:]])
spec = []
for nm in names:
    p = os.path.join("dedup", "dd_%s.txt" % nm)
    if os.path.exists(p) and os.environ.get("NODEDUP") != "1": spec.append(open(p, encoding="utf-8-sig").read().strip())
open(name + "_dd.txt", "w", encoding="utf-8").write("\n".join(spec) + "\n")
os.environ["DEDUP"] = os.path.abspath(name + "_dd.txt")
r = run("python", "-I", "build_book_mk2.py", d, name + ".html"); print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:])
t = open(name + ".html", encoding="utf-8").read()
mark = '<div class="cols pb">'
i = t.index(mark); j = t.rindex("</div></body>")
head = t[:t.index('<div class="cols">')]
q = t[:i] + "</body></html>"
a = head + t[i:j + len("</div>")] + "</body></html>" if False else head + t[i:]
open(name + "_q.html", "w", encoding="utf-8").write(q); open(name + "_a.html", "w", encoding="utf-8").write(a)
pdfs = []
for suf in ("_q", "_a"):
    out = os.path.join(sp, name + suf + ".pdf")
    for tries in range(3):
        r = run("powershell", "-NoProfile", "-File", os.path.join(sp, "printretry.ps1"), "-html", os.path.join(sp, name + suf + ".html"), "-out", out, "-tries", "2", "-maxwait", "120")
        if os.path.exists(out): break
    if not os.path.exists(out): raise SystemExit("PRINT FAILED " + name + suf)
    pdfs.append(out)
m = pymupdf.open(pdfs[0]); m.insert_pdf(pymupdf.open(pdfs[1])); m.save(name + "_raw.pdf"); n = len(m)
mm = 72 / 25.4
for k, page in enumerate(m):
    w, h = page.rect.width, page.rect.height
    txt = str(k + 1); tw = pymupdf.get_text_length(txt, fontname="helv", fontsize=6.5)
    page.insert_text(((3 * mm + w - 11 * mm) / 2 - tw / 2, h - 1.4 * mm), txt, fontsize=6.5, fontname="helv", color=(0, 0, 0))
m.save(name + "_stamped.pdf", garbage=3, deflate=True)
r = run("python", "-I", "watermark.py", name + "_stamped.pdf", name + "_final.pdf", "Mahesh PYQ")
r = run("python", "-I", os.path.join("pipe", "verify.py"), name + "_final.pdf", name + ".html")
print(r.stdout.strip() or r.stderr[-300:])
