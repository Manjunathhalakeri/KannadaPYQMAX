import shutil
shutil.copy("build_book_mk3.py", "build_book_mk3_nobullets.py")
s = open("build_book_mk3.py", encoding="utf-8-sig").read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old, s.count(old))
    s = s.replace(old, new)

# bullet splitter: long multi-sentence explanation paragraphs become a short lead-in plus bullets
rep("SEE_TXT = ", r'''_INIT = re.compile(r"^(?:[ಅ-ಔ]|[ಕ-ಹ][ಾ-ೌ]?)(?:[ಕ-ಹ]್|ಂ)?$")
def _is_abbr(tok):
    tok = re.sub(r"[*()\[\]'\"‘’“”]", "", tok)
    tok = tok.split(".")[-1]
    if not tok: return True
    if _INIT.match(tok): return True
    if re.fullmatch(r"[A-Za-z]{1,3}", tok): return True      # Dr, No, Rs, Art, vs
    if re.fullmatch(r"\d{1,2}", tok): return True            # list numbers like 1.
    return False
def split_sents(p):
    out = []; start = 0
    for m in re.finditer(r"[.?!।](?:\*\*|\)|['’”])*\s+(?=\S)", p):
        toks = re.findall(r"\S+$", p[start:m.start()])
        if toks and _is_abbr(toks[0]) and p[m.start()] == ".": continue
        out.append(p[start:m.end()].strip()); start = m.end()
    rest = p[start:].strip()
    if rest: out.append(rest)
    return out
BUL_MIN_LEN = int(os.environ.get("BUL_MIN_LEN", "300"))
def para_html(para):
    para = para.strip()
    if os.environ.get("NOBULLETS") == "1": return f"<p>{inline(para)}</p>"
    if "\n" in para: return f"<p>{inline(para)}</p>"
    ss = split_sents(para)
    if len(ss) >= 3 and len(para) >= BUL_MIN_LEN:
        lead = ""
        if ss[0].rstrip().endswith(":") and len(ss[0]) < 140:
            lead = f"<p>{inline(ss[0])}</p>"; ss = ss[1:]
        return lead + '<ul class="bl">' + "".join(f"<li>{inline(x)}</li>" for x in ss) + "</ul>"
    return f"<p>{inline(para)}</p>"

SEE_TXT = ''')
rep('''    for para in re.split(r"\\n\\s*\\n", a["core"]):
        if para.strip(): h += f"<p>{inline(para.strip())}</p>"
    for para in extra.get(qid, []):
        h += f"<p>{inline(para)}</p>"''', '''    for para in re.split(r"\\n\\s*\\n", a["core"]):
        if para.strip(): h += para_html(para)
    for para in extra.get(qid, []):
        h += para_html(para)''')
rep("li {{ margin:0; }}", "li {{ margin:0; }}\nul.bl {{ margin:0 0 0.5mm 3.4mm; }}\nul.bl li {{ margin:0 0 0.25mm 0; }}")
open("build_book_mk3.py", "w", encoding="utf-8").write(s)
print("patched")
