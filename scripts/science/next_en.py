import os, re, glob, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# usage: next_en.py N  -> prints the next N jobs (up to 3 input files of one chapter each), marks them launched
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
os.makedirs('au_en_launched', exist_ok=True)
todo = []
for f in sorted(glob.glob('au_enin/out_S*_*.txt')):
    b = os.path.basename(f)[4:-4]
    if os.path.exists('au_en_raw/out_%s.txt' % b) or os.path.exists('au_en_launched/%s' % b): continue
    todo.append(b)
jobs = []; i = 0
while i < len(todo):
    ch = todo[i].split('_')[0]; grp = [todo[i]]; i += 1
    while i < len(todo) and todo[i].split('_')[0] == ch and len(grp) < 3: grp.append(todo[i]); i += 1
    jobs.append(grp)
for grp in jobs[:n]:
    for b in grp: open('au_en_launched/%s' % b, 'w').write('1')
    print('JOB', ' '.join(grp))
print('remaining jobs not yet launched:', max(0, len(jobs) - n))
