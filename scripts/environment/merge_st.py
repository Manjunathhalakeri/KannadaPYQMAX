import io, os, re, sys, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# usage: merge_st.py Sxx -> st/out_Sxx.txt (TOPIC lines from topics_Sxx.txt + SUB/REMOVE/SEE lines of all chunks); then run mkau.py Sxx
ch = sys.argv[1]
lines = []
topics = [l.strip() for l in io.open('st/topics_%s.txt' % ch, encoding='utf-8-sig') if l.strip().startswith('TOPIC')]
lines += topics
seen_sub = set(); seen_rm = set()
nchunk = len(glob.glob('st/in_%s_??.txt' % ch)); miss = 0
for i in range(1, nchunk + 1):
    f = 'st/out_%s_%02d.txt' % (ch, i)
    if not os.path.exists(f): print('MISSING', f); miss += 1; continue
    for l in io.open(f, encoding='utf-8-sig'):
        l = l.strip()
        p = [x.strip() for x in l.split('|')]
        if p[0] == 'SUB' and len(p) >= 3:
            if p[1] in seen_sub: continue
            seen_sub.add(p[1])
        elif p[0] == 'REMOVE' and len(p) >= 3:
            seen_rm.add(p[1])
        elif p[0] not in ('SEE',): continue
        lines.append(l)
# a gid removed must not keep a SUB line
lines = [l for l in lines if not (l.startswith('SUB |') and l.split('|')[1].strip() in seen_rm)]
io.open('st/out_%s.txt' % ch, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print(ch, 'topics', len(topics), 'sub', len(seen_sub - seen_rm), 'remove', len(seen_rm), 'missing chunks', miss)
