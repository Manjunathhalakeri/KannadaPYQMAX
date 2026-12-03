import os, glob, sys, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# usage: next_au.py N [chapters comma list] -> prints N job lines (2 input files each) not done and not launched; marks launched
n = int(sys.argv[1]); only = sys.argv[2].split(',') if len(sys.argv) > 2 else None
os.makedirs('au_launched', exist_ok=True)
files = sorted(glob.glob('au/in_S*_*.txt'))
todo = []
for f in files:
    b = os.path.basename(f)[3:-4]   # S01_05
    ch = b.split('_')[0]
    if only and ch not in only: continue
    if os.path.exists('au/out_%s.txt' % b) or os.path.exists('au_launched/%s' % b): continue
    todo.append(b)
out = []
i = 0
while i < len(todo) and len(out) < n:
    job = [todo[i]]
    if i + 1 < len(todo) and todo[i + 1].split('_')[0] == todo[i].split('_')[0]: job.append(todo[i + 1]); i += 1
    i += 1
    for b in job: open('au_launched/%s' % b, 'w').write('1')
    out.append(job)
for job in out: print(' '.join(job))
print('REMAINING', len(todo) - sum(len(j) for j in out))
