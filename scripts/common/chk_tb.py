import re,sys
d=sys.argv[1]
src=open(d+r'\src_H28.txt',encoding='utf-8').read()
ids=set(re.findall(r'^=== (H\d+)',src,re.M))
t=open(d+r'\extras_tb.md',encoding='utf-8').read()
blocks=re.split(r'(?m)^## after=',t)[1:]
seen=set();tab=mm=0
for b in blocks:
    lines=b.strip().split('\n'); g=lines[0].strip()
    if g not in ids: print('MISSING',g)
    if g in seen: print('DUP',g)
    seen.add(g)
    body=lines[2:]
    if body and body[0].startswith('@mindmap'):
        mm+=1; br=[l for l in body[1:] if l.startswith('- ')]
        if not 3<=len(br)<=6: print('branches',g,len(br))
        for l in br:
            lab,_,leaves=l[2:].partition(': ')
            if len(lab.split())>4 or ':' in lab: print('label',g,lab)
            lv=leaves.split(';')
            if not 1<=len(lv)<=4: print('leaves',g,len(lv))
            for x in lv:
                if len(x.split())>7: print('long leaf',g,x)
        if '|' in b: print('pipe',g)
    else:
        tab+=1; rows=[l for l in body if l.startswith('|')]
        cols=rows[0].count('|')-1
        if not 2<=cols<=4: print('cols',g,cols)
        if not 3<=len(rows)-2<=9: print('rows',g,len(rows)-2)
        for r in rows:
            if r.count('|')-1!=cols: print('colmismatch',g,r[:40])
if '\u2014' in t: print('EMDASH')
print('tables',tab,'mindmaps',mm)
