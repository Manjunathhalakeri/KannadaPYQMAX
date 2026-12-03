import io, re, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ch = sys.argv[1] if len(sys.argv) > 1 else 'G01'
bad = 0
def parse(txt):
    d = {}
    for blk in re.split(r'\n(?====\s)', '\n' + txt):
        blk = blk.strip('\n'); m = re.match(r'^=== (G\d{5}) \|', blk)
        if m: d[m.group(1)] = blk
    return d
for f in sorted(glob.glob('au/out_%s_*.txt' % ch)):
    nn = re.search(r'_(\d\d)\.txt', f).group(1)
    e = 'au_en/out_%s_%s.txt' % (ch, nn)
    if not os.path.exists(e): print('MISSING', e); bad += 1; continue
    k = parse(io.open(f, encoding='utf-8-sig').read()); t = io.open(e, encoding='utf-8-sig').read(); n = parse(t)
    if re.search(r'[ಀ-೿]', t): print(e, 'has Kannada'); bad += 1
    if list(k) != list(n): print(e, 'entry ids differ: kn %d en %d' % (len(k), len(n))); bad += 1
    for g, blk in n.items():
        L = blk.split('\n'); opts = [x for x in L if re.match(r'^\([A-E]\) ', x)]
        ans = [x for x in L if x.startswith('ANS: ')]
        ko = [x for x in k.get(g, '').split('\n') if re.match(r'^\([A-E]\) ', x)]
        ok = len(opts) == len(ko) and len(ans) == 1 and any(x.startswith('E: ') for x in L)
        if ok:
            m = re.match(r'^ANS: \(([A-E])\) (.*)$', ans[0]); ok = bool(m) and ('(%s) %s' % m.groups()) in opts
            ka = [x for x in k[g].split('\n') if x.startswith('ANS: ')]
            if ok and ka and ka[0][6] != ans[0][6]: print(g, 'ANSWER LETTER differs from Kannada'); bad += 1
        if not ok: print('bad', g, e); bad += 1
        body = '\n'.join(x for x in L if not (x.startswith('(') and re.match(r'^\([A-E]\) ', x)) and not x.startswith('ANS:') and not x.startswith('==='))
        if re.search(r'\([A-E]\)', body.replace('Assertion (A)', '').replace('Reason (R)', '')): print('capital bracket', g); bad += 1
        for x in L:
            if x.startswith('T: ') and re.search(r'\*\*Mnemonic:\*\*([^|]|\|(?!\|))*\|(?!\|)', x.split('||')[0] + '|'): pass
        if blk.count('**') % 2: print('unbalanced bold', g); bad += 1
print(ch, 'problems', bad)
