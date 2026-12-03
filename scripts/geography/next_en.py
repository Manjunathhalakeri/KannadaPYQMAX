import os, re, glob, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# usage: next_en.py N  -> prints the next N jobs (up to 3 Kannada out files of one chapter each) and marks them launched
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
os.makedirs('au_en/launched', exist_ok=True)
todo = []
for c in range(1, 26):
    ch = 'G%02d' % c
    for f in sorted(glob.glob('au/out_%s_*.txt' % ch)):
        nn = re.search(r'_(\d\d)\.txt', f).group(1)
        if os.path.exists('au_en/out_%s_%s.txt' % (ch, nn)) or os.path.exists('au_en/launched/%s_%s' % (ch, nn)): continue
        todo.append((ch, nn))
jobs = []; i = 0
while i < len(todo):
    ch = todo[i][0]; grp = [todo[i][1]]; i += 1
    while i < len(todo) and todo[i][0] == ch and len(grp) < 4: grp.append(todo[i][1]); i += 1
    jobs.append((ch, grp))
for ch, grp in jobs[:n]:
    for nn in grp: open('au_en/launched/%s_%s' % (ch, nn), 'w').write('1')
    print('JOB', ch, ' '.join(grp))
print('remaining jobs not yet launched:', max(0, len(jobs) - n))
