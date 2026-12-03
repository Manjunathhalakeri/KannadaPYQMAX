import io, re, os, sys, glob, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# usage: assemble_pol.py Kxx -> book_en/Kxx/{src,dd,meta,extras} + conv.py
ch = sys.argv[1]
TITLES = {
 'K01': 'Historical Background of the Indian Constitution (1773 to 1947)',
 'K02': 'Making of the Constitution: The Constituent Assembly (1946-1950)',
 'K03': 'Salient Features, Sources and Structure of the Constitution',
 'K04': 'The Preamble of the Constitution',
 'K05': 'Union and its Territory',
 'K06': 'Citizenship',
 'K07': 'Fundamental Rights',
 'K08': 'Directive Principles of State Policy',
 'K09': 'Fundamental Duties',
 'K10': 'Amendment of the Constitution',
 'K11': 'Basic Structure of the Constitution',
 'K12': 'System of Government',
 'K13': 'Centre-State Relations',
 'K14': 'Emergency Provisions',
 'K15': 'Union Executive',
 'K16': 'State Executive',
 'K17A': 'Parliament - Part 1 of 2: Parliament, Houses, Members and Presiding Officers',
 'K17B': 'Parliament - Part 2 of 2: Sessions, Business, Legislation, Finance, Committees and Privileges',
 'K18': 'State Legislature',
 'K19': 'Judiciary',
 'K20': 'Constitutional Bodies',
 'K21': 'Non-Constitutional Bodies',
 'K22': 'Scheduled and Tribal Areas',
 'K23': 'Special Provisions Relating to Certain Classes',
 'K24': 'Local Government',
 'K25': 'Political Theory',
 'K26': 'Miscellaneous',
}
NUM = {'K17A': 17, 'K17B': 17}
n = NUM[ch] if ch in NUM else int(ch[1:])
def stems():
    return [os.path.basename(f)[4:-4] for f in sorted(glob.glob('book/%s/src_*.txt' % ch))]
src = []
for s in stems():
    p = 'en_out/%s_%s.txt' % (ch, s)
    if not os.path.exists(p): print('MISSING', p); sys.exit(1)
    src.append(io.open(p, encoding='utf-8-sig').read().strip('\n'))
ext = []
for f in sorted(glob.glob('en_in/X_%s_*.md' % ch)):
    p = 'en_out/' + os.path.basename(f)
    if not os.path.exists(p): print('MISSING', p); sys.exit(1)
    ext.append(io.open(p, encoding='utf-8-sig').read().strip('\n'))
def fix_blocks(txt):
    # a '###'/'##' heading line inside an entry would end the entry early in conv.py: move it after the entry's last line
    parts = re.split(r'\n(?==== )', txt)
    out = []
    for p in parts:
        if not p.startswith('=== '): out.append(p); continue
        lines = p.split('\n'); keep = []; heads = []
        for ln in lines:
            ln = re.sub(r'^[TSE]: (#{2,3} )', r'\1', ln)
            if re.match(r'^#{2,3} ', ln): heads.append(ln)
            else: keep.append(ln)
        while keep and keep[-1] == '': keep.pop()
        out.append('\n'.join(keep) + (('\n\n' + '\n\n'.join(heads)) if heads else ''))
    return '\n\n'.join(x.strip('\n') for x in out)
src = [fix_blocks(s) for s in src]
os.makedirs('book_en/%s' % ch, exist_ok=True)
for f in glob.glob('book_en/%s/src_*.txt' % ch): os.remove(f)
io.open('book_en/%s/src_%s.txt' % (ch, ch), 'w', encoding='utf-8').write('\n\n'.join(src) + '\n')
io.open('book_en/%s/extras_tb.md' % ch, 'w', encoding='utf-8').write(('\n\n'.join(ext) + '\n') if ext else '')
dd = 'book/%s/dd.txt' % ch
io.open('book_en/%s/dd.txt' % ch, 'w', encoding='utf-8').write(io.open(dd, encoding='utf-8-sig').read() if os.path.exists(dd) else '')
io.open('book_en/%s/meta.txt' % ch, 'w', encoding='utf-8').write(
    'title=Chapter %d: %s\nsub=Previous-year questions from UPSC CSE, CDS, NDA, CAPF, SSC, RRB, state public service commissions and KPSC/KSP/KEA (Karnataka) exams, arranged chapter-wise; each question is followed by its answer and explanation.\ndoctitle=Polity Chapter %s (English)\n' % (n, TITLES[ch], ch[1:]))
r = subprocess.run(['python', '../conv.py', 'book_en/%s' % ch], capture_output=True, text=True, encoding='utf-8', errors='replace')
nent = len(re.findall(r'^=== [A-Z0-9]+ \|', '\n'.join(src), re.M))
print(ch, 'entries', nent, 'extras blocks', len(re.findall(r'^## after=', '\n'.join(ext), re.M))); print(r.stdout.strip()[-200:], r.stderr[-300:])

