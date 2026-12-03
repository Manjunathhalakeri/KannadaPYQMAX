import re, io, os
# Creates build_book_c.py (colour edition) from build_book_mk3.py by swapping ONLY the CSS block (fonts + colours); layout logic is untouched.
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
src = io.open("build_book_mk3.py", encoding="utf-8").read()
a = src.index('CSS = f"""'); b = src.index('"""', a + 12) + 3
NEW = r'''CSS = f"""
@font-face {{ font-family:"NK"; src:url("file:///{FDIR}/NotoSansKannada-Regular.ttf"); font-weight:400; }}
@font-face {{ font-family:"NK"; src:url("file:///{FDIR}/NotoSansKannada-SemiBold.ttf"); font-weight:600; }}
@font-face {{ font-family:"NK"; src:url("file:///{FDIR}/NotoSansKannada-Bold.ttf"); font-weight:700; }}
@font-face {{ font-family:"NL"; src:url("file:///{FDIR}/NotoSans-Regular.ttf"); font-weight:400; }}
@font-face {{ font-family:"NL"; src:url("file:///{FDIR}/NotoSans-SemiBold.ttf"); font-weight:600; }}
@font-face {{ font-family:"NL"; src:url("file:///{FDIR}/NotoSans-Bold.ttf"); font-weight:700; }}
@page {{ size: {PAGE_W} {PAGE_H}; margin: 7mm 3mm 5mm 11mm; }}
html, body {{ margin:0; padding:0; }}
* {{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
b, strong, th {{ font-weight:700; }}
b, strong {{ color:#c00000; }}
body {{ font-family: 'NL', 'NK', 'Nirmala UI', Arial, sans-serif; font-weight:600; font-size:7.4pt; line-height:1.26; color:#000; }}
h1 {{ font-size:11.5pt; margin:0 0 1.4mm 0; padding:1.4mm 2.4mm 0.6mm 2.4mm; column-span:all; color:#ffd60a; background:linear-gradient(90deg,#064e3b 0%,#047857 100%); border-radius:1.6mm 1.6mm 0 0; }}
.sub {{ font-size:7pt; margin:-1.4mm 0 1.8mm 0; padding:0.4mm 2.4mm 1.4mm 2.4mm; column-span:all; color:#ecfdf5; background:linear-gradient(90deg,#064e3b 0%,#047857 100%); border-radius:0 0 1.6mm 1.6mm; }}
.cols {{ column-count:3; column-gap:4mm; column-rule:0.5pt solid #6ee7b7; column-fill:auto; }}
h2 {{ font-size:8.6pt; margin:2mm 0 0.8mm 0; padding-bottom:0.3mm; border-bottom:0.7pt solid #10b981; color:#065f46; break-after:avoid; }}
p {{ margin:0 0 0.45mm 0; text-align:left; }}
p, li, td, th, h2, .mmt, .mmc {{ overflow-wrap:anywhere; }}
.qb {{ break-inside:avoid; margin-top:1.1mm; border-left:0.9mm solid #10b981; padding-left:1mm; {"break-after:avoid;" if os.environ.get("INLINE") == "1" else ""} }}
.ab {{ margin-top:1.6mm; border:0.6pt solid #065f46; background:rgba(240,253,244,0.55); padding:0.6mm 0.9mm 0.4mm 0.9mm; box-decoration-break:clone; -webkit-box-decoration-break:clone; border-radius:0.8mm; }}
.gap {{ margin-top:1.6mm; }}
.pb {{ break-before:page; }}
h2.part {{ font-size:10pt; border-bottom:0.8pt solid #10b981; margin-top:0; }}
h2.ansh {{ margin-top:2.5mm; border:0.8pt solid #3b3893; background:#3b3893; color:#ffd60a; padding:0.5mm 1mm; font-size:9pt; }}
.q {{ font-size:8pt; font-weight:700; color:#065f46; }}
.q b, th b, .tt b, .mml b, .mmc b {{ color:#065f46; }}
.tag {{ font-weight:600; font-size:6.6pt; color:#3b4252; }}
.opr {{ margin:0 0 0.3mm 3.2mm; font-size:7.5pt; line-height:1.32; color:#000; }}
.opn {{ display:inline-block; width:48%; vertical-align:top; }}
.opw {{ display:block; text-indent:-3.2mm; margin-left:3.2mm; }}
.op, .st {{ font-size:7.5pt; margin-left:3.2mm; text-indent:-3.2mm; margin-bottom:0.3mm; color:#000; }}
.st0 {{ font-size:7.5pt; color:#000; }}
.ans {{ font-weight:700; font-size:7.6pt; margin:-0.6mm -0.9mm 0.6mm -0.9mm; padding:0.4mm 0.9mm; background:linear-gradient(90deg,#064e3b 0%,#047857 100%); color:#fff; border-radius:0.8mm 0.8mm 0 0; }}
.ans b, .ans .r {{ color:#fff; }}
.h b {{ color:#ffd60a; }}
.see b, .vv b, .tt b {{ color:inherit; }}
.vv {{ font-weight:700; font-size:7.4pt; margin:0.5mm 0 0.2mm 0; break-after:avoid; color:#065f46; }}
.h {{ font-weight:700; font-size:7.2pt; margin-top:0.8mm; break-after:avoid; background:#3b3893; color:#ffd60a; text-align:center; padding:0.2mm 0; border-radius:0.6mm; }}
.h.r {{ color:#ffd60a; background:#3b3893; }}
.r {{ color:#c00000; font-weight:700; }}
ul {{ margin:0 0 0.4mm 3.2mm; padding:0; }}
li {{ margin:0; }}
ul.bl {{ margin:0 0 0.5mm 3.4mm; }}
ul.bl li {{ margin:0 0 0.25mm 0; }}
li::marker {{ color:#047857; }}
b.lb {{ color:#047857 !important; }}
.tbl {{ break-inside:avoid; margin:1mm 0 1.2mm 0; }}
.tt {{ font-weight:700; font-size:7pt; margin-bottom:0.3mm; color:#065f46; }}
table {{ border-collapse:collapse; width:100%; font-size:6.5pt; line-height:1.3; table-layout:fixed; }}
th, td {{ border:0.3pt solid #6ee7b7; padding:0.3mm 0.6mm; vertical-align:top; text-align:left; background:rgba(255,255,255,0.35); }}
th {{ font-weight:700; background:#d1fae5; color:#065f46; }}
.el {{ margin-top:0.3mm; }}
.see {{ margin-top:0.5mm; font-weight:700; border-top:0.4pt dashed #047857; padding-top:0.3mm; color:#065f46; }}
.mm {{ font-size:6.7pt; line-height:1.45; }}
.mmc {{ border:0.6pt solid #047857; background:#d1fae5; color:#065f46; border-radius:1.2mm; text-align:center; font-weight:700; padding:0.4mm 1mm; margin:0.3mm 5mm 0 5mm; font-size:6.9pt; }}
.mmb {{ margin-left:7mm; border-left:0.5pt solid #047857; padding:0.6mm 0 0.2mm 0; display:flex; align-items:flex-start; }}
.mmk {{ flex:0 0 2.2mm; border-top:0.5pt solid #047857; margin-top:1.3mm; margin-right:0.7mm; }}
.mmt {{ flex:1 1 auto; }}
.mml {{ font-weight:700; border:0.4pt solid #047857; background:#ecfdf5; color:#065f46; border-radius:0.8mm; padding:0 0.8mm; }}
"""'''
out = src[:a] + NEW + src[b:]
_old = r'''    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)'''
_lab = r'''    s = re.sub(r"\*\*(Elimination:|Special point:|Mnemonic:|ನೆನಪಿನ ಸೂತ್ರ \(Mnemonic\):)\*\*", r'<b class="lb">\1</b>', s)''' + "\n"
assert _old in out
out = out.replace(_old, _lab + _old)
io.open("build_book_c.py", "w", encoding="utf-8").write(out)
print("ok", len(out))






