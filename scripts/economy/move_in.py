import json, io, os, re, glob
# run ONCE after all st/out_Gxx.txt exist and BEFORE mkau: re-adds questions that the structure agents MOVEd to another chapter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
moves = {}      # gid -> target chapter
dropped = []    # gid moved to X
for f in sorted(glob.glob('st/out_G*.txt')):
    src = re.search(r'out_(G\d+)', f).group(1)
    for l in io.open(f, encoding='utf-8-sig'):
        p = [x.strip() for x in l.strip().split('|')]
        if len(p) >= 3 and p[0] == 'MOVE':
            if re.fullmatch(r'G\d\d', p[2]) and p[2] != src: moves[p[1]] = p[2]
            else: dropped.append(p[1])
D = {}
for f in glob.glob('dedup_G*.json'):
    ch = re.search(r'dedup_(G\d+)\.json', f).group(1)
    D[ch] = json.load(io.open(f, encoding='utf-8'))
added = {}
for g, tgt in moves.items():
    if tgt not in D: continue
    if any(g in d['keep'] for c, d in D.items() if c == tgt): continue
    D[tgt]['keep'].append(g); added[tgt] = added.get(tgt, 0) + 1
for ch, d in D.items():
    json.dump(d, io.open('dedup_%s.json' % ch, 'w', encoding='utf-8'), ensure_ascii=False)
json.dump({'moved_in': added, 'dropped_not_economics': dropped}, io.open('moved_log.json', 'w', encoding='utf-8'))
print('moved to other chapters', len(moves), 'by target', added, '| dropped as not economics', len(dropped))
