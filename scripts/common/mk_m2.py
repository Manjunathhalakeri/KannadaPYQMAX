src = open("build_book.py", encoding="utf-8").read()
def rep(a, b):
    global src
    if a not in src: raise SystemExit("pattern not found: " + a[:70])
    src = src.replace(a, b)

# 1) tables: read tables.md + extras_*.md, several blocks per ID, mind maps
rep('ttext = rd("tables.md") if os.path.exists(os.path.join(parts, "tables.md")) else ""',
    'ttext = (rd("tables.md") if os.path.exists(os.path.join(parts, "tables.md")) else "") + "\\n" + "\\n".join(rd(n) for n in lst("extras_"))')
old_tables = src[src.index("# ---------- tables ----------"):src.index("# ---------- checks ----------")]
new_tables = '''# ---------- tables and mind maps ----------
tables = {}
for sec in re.split(r"(?m)^## after=", ttext):
    sec = sec.strip()
    if not sec: continue
    qid, _, rest = sec.partition("\\n")
    title = ""; rows = []; center = None; branches = []
    for ln in rest.splitlines():
        if ln.startswith("### "): title = ln[4:].strip()
        elif ln.startswith("@mindmap"): center = ln[len("@mindmap"):].strip()
        elif center is not None and ln.startswith("- "):
            lab, _, leaves = ln[2:].partition(":")
            branches.append((lab.strip(), [x.strip() for x in leaves.split(";") if x.strip()]))
        elif ln.startswith("|") and not re.match(r"^\\|\\s*-", ln):
            rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
    if center is not None:
        h = '<div class="tbl mm"><p class="tt">' + inline(title) + '</p><div class="mmc">' + inline(center) + '</div>'
        for lab, leaves in branches:
            h += '<div class="mmb"><span class="mmk"></span><span class="mmt"><span class="mml">' + inline(lab) + '</span> ' + "; ".join(inline(x) for x in leaves) + '</span></div>'
        h += "</div>"
    else:
        h = '<div class="tbl"><p class="tt">' + inline(title) + '</p><table>'
        for i, r in enumerate(rows):
            tag = "th" if i == 0 else "td"
            h += "<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in r) + "</tr>"
        h += "</table></div>"
    tables[qid.strip()] = tables.get(qid.strip(), "") + h
print("table/mindmap blocks for", len(tables), "questions; unknown ids:", [k for k in tables if k not in ids])

'''
src = src.replace(old_tables, new_tables)

# 2) answer rendering: elimination right after the answer, mnemonic / special point after the explanation
rep("""    h += '<p class="h">EXPLANATION</p>'""",
    """    tips = [t.strip() for t in a["elim"].split(" || ") if t.strip()]
    for t in tips:
        if t.startswith("**Elimination:**"): h += f'<p class="el">{inline(t)}</p>'
    h += '<p class="h">EXPLANATION</p>'""")
rep("""        h += f'<p><b>Elimination logic:</b> {inline(a["elim"])}</p>'""",
    """        for t in tips:
            if not t.startswith("**Elimination:**"): h += f'<p>{inline(t)}</p>'""")

# 3) css for mind maps and the elimination line
rep("th {{ font-weight:bold; }}",
    """th {{ font-weight:bold; }}
.el {{ margin-top:0.3mm; }}
.mm {{ font-size:6.8pt; line-height:1.2; }}
.mmc {{ border:0.6pt solid #000; border-radius:1.2mm; text-align:center; font-weight:bold; padding:0.4mm 1mm; margin:0.3mm 5mm 0 5mm; font-size:7pt; }}
.mmb {{ margin-left:7mm; border-left:0.5pt solid #000; padding:0.6mm 0 0.2mm 0; display:flex; align-items:flex-start; }}
.mmk {{ flex:0 0 2.2mm; border-top:0.5pt solid #000; margin-top:1.3mm; margin-right:0.7mm; }}
.mmt {{ flex:1 1 auto; }}
.mml {{ font-weight:bold; border:0.4pt solid #000; border-radius:0.8mm; padding:0 0.8mm; }}""")
open("build_book_m2.py", "w", encoding="utf-8").write(src)
print("ok")
