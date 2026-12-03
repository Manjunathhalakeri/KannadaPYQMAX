import io, re, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# usage: check_hist_en.py [Hxx ...]  -> compares en_out with en_in chunk by chunk
chs = sys.argv[1:] or sorted(os.path.basename(d) for d in glob.glob('book/H??'))
bad = 0
def entries(txt):
    d = {}
    for blk in re.split(r'\n(?====\s)', '\n' + txt):
        blk = blk.strip('\n'); m = re.match(r'^=== (H\d{5}) \|', blk)
        if m: d[m.group(1)] = blk
    return d
for ch in chs:
    for f in sorted(glob.glob('en_in/%s_*.txt' % ch)):
        nn = re.search(r'_(\d+)\.txt$', f).group(1)
        e = 'en_out/%s_%s.txt' % (ch, nn)
        if not os.path.exists(e): print('MISSING', e); bad += 1; continue
        a = io.open(f, encoding='utf-8').read(); t = io.open(e, encoding='utf-8-sig').read()
        k = entries(a); n = entries(t)
        if re.search(r'[ಀ-೿]', t): print(e, 'has Kannada'); bad += 1
        if list(k) != list(n): print(e, 'entry ids differ: in %d out %d' % (len(k), len(n))); bad += 1; continue
        hk = len(re.findall(r'^### ', a, re.M)); hn = len(re.findall(r'^### ', t, re.M))
        if hk != hn: print(e, 'topic headings differ', hk, hn); bad += 1
        for g, blk in n.items():
            L = blk.split('\n'); opts = [x for x in L if re.match(r'^\([A-E]\) ', x)]
            ans = [x for x in L if x.startswith('ANS: ')]
            ko = [x for x in k[g].split('\n') if re.match(r'^\([A-E]\) ', x)]
            ok = len(opts) == len(ko) and len(ans) == 1 and any(x.startswith('E: ') for x in L)
            if ok:
                m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0]); ok = bool(m) and ('(%s) %s' % m.groups()) in opts
                ka = [x for x in k[g].split('\n') if x.startswith('ANS: ')]
                if ok and ka and ka[0][6] != ans[0][6]: print(g, 'ANSWER LETTER differs'); bad += 1
            if not ok: print('bad', g, e); bad += 1
            if blk.count('**') % 2: print('unbalanced bold', g); bad += 1
    for f in sorted(glob.glob('en_in/X_%s_*.md' % ch)):
        nn = re.search(r'_(\d+)\.md$', f).group(1)
        e = 'en_out/X_%s_%s.md' % (ch, nn)
        if not os.path.exists(e): print('MISSING', e); bad += 1; continue
        a = io.open(f, encoding='utf-8').read(); t = io.open(e, encoding='utf-8-sig').read()
        if re.search(r'[ಀ-೿]', t): print(e, 'has Kannada'); bad += 1
        if re.findall(r'^## after=\S+', a, re.M) != re.findall(r'^## after=\S+', t, re.M): print(e, 'blocks differ'); bad += 1
        if a.count('@mindmap') != t.count('@mindmap'): print(e, 'mindmaps differ'); bad += 1
        if len(re.findall(r'^\|', a, re.M)) != len(re.findall(r'^\|', t, re.M)): print(e, 'table rows differ'); bad += 1
print('problems', bad)
