import re
s = open("build_book_mk.py", encoding="utf-8").read()

# 1. options inline
old = s[s.index("def render_question(qid):"):s.index("def klabel(s):")]
new = '''def render_question(qid):
    q = q_entries[qid]
    n = num[qid]
    h = f'<div class="qb"><p class="q"><b>{n}.</b> {inline(q["stem"])} <span class="tag">[{inline(norm_tags(q["tags"]))}]</span></p>'
    opts = []
    def flush():
        nonlocal h, opts
        if opts:
            longest = max(len(re.sub(r"\\*\\*|!!", "", o)) for o in opts)
            cls = "opw" if longest > 26 else "opn"
            h += '<p class="opr">' + "".join(f'<span class="{cls}">{inline(o)}</span>' for o in opts) + '</p>'
            opts = []
    for ln in q["lines"]:
        if re.match(r"^\\([A-D]\\)\\s", ln):
            opts.extend(split_options(ln))
        else:
            flush()
            if re.match(r"^(\\d{1,2}[.)]|\\(?[ivxIVX]{1,4}[.)]|[A-Ea-e][.)]|\\([a-eivx0-9]{1,4}\\))\\s", ln):
                h += f'<p class="st">{inline(ln)}</p>'
            else:
                h += f'<p class="st0">{inline(ln)}</p>'
    flush()
    h += "</div>"
    return h

'''
s = s.replace(old, new)

# 2. answer box: always wrap
s = s.replace('wrap = os.environ.get("NOAB") != "1"', 'wrap = True')

# 3. css
s = s.replace("margin: 3mm; }}", "margin: 3mm 11mm 3mm 3mm; }}")
s = s.replace("column-gap:3.5mm; column-fill:auto; }}", "column-gap:4mm; column-rule:0.5pt solid #000; column-fill:auto; }}")
s = s.replace(".ab {{ margin-top:1.6mm; }}", ".ab {{ margin-top:1.6mm; border:0.6pt solid #000; padding:0.6mm 0.9mm 0.4mm 0.9mm; box-decoration-break:clone; -webkit-box-decoration-break:clone; }}")
s = s.replace(".op, .st {{", ".opr {{ margin:0 0 0.3mm 3.2mm; font-size:7.7pt; line-height:1.3; }}\n.opn {{ display:inline-block; width:48%; vertical-align:top; }}\n.opw {{ display:block; text-indent:-3.2mm; margin-left:3.2mm; }}\n.op, .st {{")
s = s.replace(".h {{ font-weight:bold; font-size:7.4pt; margin-top:0.8mm; break-after:avoid; }}", ".h {{ font-weight:bold; font-size:7.4pt; margin-top:0.8mm; break-after:avoid; background:#000; color:#fff; text-align:center; padding:0.2mm 0; }}\n.h.r {{ color:#fff; }}")
s = s.replace(".h.r {{ color:#fff; }}", ".h.r {{ color:#fff; background:#000; }}")
open("build_book_mk2.py", "w", encoding="utf-8").write(s)
print("ok")
