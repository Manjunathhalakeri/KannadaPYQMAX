import os, glob, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# usage: next_en.py N -> prints the next N jobs (up to 4 source chunks or 2 extras chunks of one chapter each) and marks them
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
os.makedirs('en_launched', exist_ok=True)
def todo(pattern, prefix=''):
    out = []
    for f in sorted(glob.glob('en_in/' + pattern)):
        name = os.path.basename(f)[:-4] if f.endswith('.txt') else os.path.basename(f)[:-3]
        ext = '.txt' if f.endswith('.txt') else '.md'
        if os.path.exists('en_out/' + name + ext) or os.path.exists('en_launched/' + name): continue
        out.append(name + ext)
    return out
jobs = []
for kind, pat, k in (('SRC', 'K??*_*.txt', 6), ('EXT', 'X_K??*_*.md', 2)):
    lst = todo(pat); i = 0
    while i < len(lst):
        ch = lst[i].split('_')[0] if kind == 'SRC' else lst[i].split('_')[1]
        grp = [lst[i]]; i += 1
        while i < len(lst) and len(grp) < k and (lst[i].split('_')[0] if kind == 'SRC' else lst[i].split('_')[1]) == ch:
            grp.append(lst[i]); i += 1
        jobs.append((kind, ch, grp))
for kind, ch, grp in jobs[:n]:
    for g in grp: open('en_launched/' + g.rsplit('.', 1)[0], 'w').write('1')
    print('JOB', kind, ' '.join(grp))
print('remaining jobs not yet launched:', max(0, len(jobs) - n))

