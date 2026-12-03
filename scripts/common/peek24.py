import re, glob
t = {}
for f in glob.glob('parts24/src_*.txt'):
    for m in re.finditer(r'(?ms)^=== (\S+) \| (.*?)\n(.*?)(?=^===|^#|\Z)', open(f, encoding='utf-8-sig').read()):
        t[m.group(1)] = m.group(3).split('\n')
for g in [['LA8','LB97'],['LA11','LB100'],['LA29','LA31'],['LA81','LA82'],['LA90','LD56'],['LB19','LD25'],['LC4','LD12']]:
    for i in g:
        l = t.get(i, [])
        print(i, (l[0][:120] if l else 'MISSING'), '|', [x for x in l if x.startswith('ANS')][:1])
    print()
for ln in open('parts24/src_245_a.txt', encoding='utf-8-sig'):
    if 'erification' in ln:
        print('VERIF:', ln.strip())
