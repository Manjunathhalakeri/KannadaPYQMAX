import io, re, os, sys, glob, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# usage: assemble_hist_en.py Hxx -> book_en/Hxx/{src,dd,meta,extras} + conv.py
ch = sys.argv[1]
def num(f): return int(re.search(r'_(\d+)\.(txt|md)$', f).group(1))
src = []
for f in sorted(glob.glob('en_out/%s_*.txt' % ch), key=num):
    src.append(io.open(f, encoding='utf-8-sig').read().strip('\n'))
ext = []
for f in sorted(glob.glob('en_out/X_%s_*.md' % ch), key=num):
    ext.append(io.open(f, encoding='utf-8-sig').read().strip('\n'))
os.makedirs('book_en/%s' % ch, exist_ok=True)
io.open('book_en/%s/src_%s.txt' % (ch, ch), 'w', encoding='utf-8').write('\n\n'.join(src) + '\n')
io.open('book_en/%s/extras_tb.md' % ch, 'w', encoding='utf-8').write(('\n\n'.join(ext) + '\n') if ext else '')
dd = 'book/%s/dd.txt' % ch
io.open('book_en/%s/dd.txt' % ch, 'w', encoding='utf-8').write(io.open(dd, encoding='utf-8-sig').read() if os.path.exists(dd) else '')
cn = ''
for l in io.open('chapters.txt', encoding='utf-8'):
    p = [x.strip() for x in l.split('|')]
    if len(p) >= 2 and p[0] == ch: cn = p[1]
m = re.search(r'\(([^()]*)\)\s*$', cn); cn = m.group(1) if m else cn
n = int(ch[1:])
io.open('book_en/%s/meta.txt' % ch, 'w', encoding='utf-8').write(
    'title=Chapter %d: %s\nsub=Previous-year questions from UPSC CSE, CDS, NDA, CAPF, SSC, RRB, state public service commissions and KPSC/KSP/KEA (Karnataka) exams, arranged chapter-wise; each question is followed by its answer and explanation.\ndoctitle=History Chapter %d (English)\n' % (n, cn, n))
r = subprocess.run(['python', '../conv.py', 'book_en/%s' % ch], capture_output=True, text=True, encoding='utf-8', errors='replace')
nent = len(re.findall(r'^=== H', '\n'.join(src), re.M))
print(ch, 'entries', nent, 'extras blocks', len(re.findall(r'^## after=', '\n'.join(ext), re.M))); print(r.stdout.strip()[-200:], r.stderr[-300:])
