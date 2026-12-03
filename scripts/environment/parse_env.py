import re, io, sys, json
sys.stdout.reconfigure(encoding="utf-8")
JUNK = re.compile(r"^\s*(Click Here to Get More Exclusive Ebooks|Join @yct_hub.*|search on TG-@Freepdfhall|YCT|Environment\s*&\s*Ecology|\d{1,3})\s*$")
def prep(src, dst):
    t = open(src, encoding="utf-8").read().replace("\t", " ")
    out = []
    for ln in t.split("\n"):
        if JUNK.match(ln):
            continue
        out.append(ln)
    open(dst, "w", encoding="utf-8").write("\n".join(out))
# keep page markers: junk regex does not match them (they contain letters)
prep("txt_1588.txt", "txt_yct_c.txt"); prep("txt_pw.txt", "txt_pw_c.txt")
_t = open("txt_pw_c.txt", encoding="utf-8").read(); _i = _t.index("=====PAGE 8=====")
open("txt_pw_c.txt", "w", encoding="utf-8").write(_t[_i:])
import parse_misc as pm
HEAD = re.compile(r"^(.{0,90}?)\b0?1\.\s+(?=\S)")
for name, fn in (("yct", "txt_yct_c.txt"), ("pw", "txt_pw_c.txt")):
    rows = pm.parse_inline(name, fn, True)
    fixed = 0
    for r in rows:
        if r["ref"].endswith("#1"):
            m = HEAD.match(r["stem"])
            if m and not re.search(r"following|\?|:|\bthe\b|statement|consider|which|assertion", m.group(1), re.I):
                r["stem"] = r["stem"][m.end():]; fixed += 1
    print(name, "stem prefix fixed", fixed)
    pm.dump(name, rows)

