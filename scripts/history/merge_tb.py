import sys,re
d=sys.argv[1]
src=open(d+r'\src_H24.txt',encoding='utf-8').read().split('\n')
order=[];
for l in src:
    if l.startswith('=== '): order.append(l[4:].split('|')[0].strip())
pos={g:i for i,g in enumerate(order)}
txt=''
for p in ['extras_tb.md','extras_tb_p2.md','extras_tb_p3.md','extras_tb_p4.md']:
    txt+=open(d+'\\'+p,encoding='utf-8').read().strip()+'\n\n'
blocks=[b.strip() for b in re.split(r'(?m)^(?=## after=)',txt) if b.strip()]
ids=[re.match(r'## after=(\S+)',b).group(1) for b in blocks]
errs=[]
from collections import Counter
for g,c in Counter(ids).items():
    if c>1: errs.append('dup '+g)
for g in ids:
    if g not in pos: errs.append('missing '+g)
nt=nm=0
for b in blocks:
    g=ids[blocks.index(b)]
    L=b.split('\n')
    if not L[1].startswith('### '): errs.append(g+' no title')
    if '\u2014' in b or '\u2013' in b: errs.append(g+' dash')
    if '@mindmap' in b:
        nm+=1
        if '|' in b: errs.append(g+' pipe in mm')
        br=[l for l in L[3:] if l.startswith('- ')]
        if not 3<=len(br)<=6: errs.append(g+' branches %d'%len(br))
        for l in br:
            lab,_,leaves=l[2:].partition(': ')
            if ':' in lab or len(lab.split())>4: errs.append(g+' label '+lab)
            lv=[x.strip() for x in leaves.split(';')]
            if not 1<=len(lv)<=4: errs.append(g+' leaves %d %s'%(len(lv),lab))
            for x in lv:
                if len(x.split())>7: errs.append(g+' long leaf '+x)
        c=L[2].replace('@mindmap','').split()
        if not 2<=len(c)<=5: errs.append(g+' central %d'%len(c))
    else:
        nt+=1
        rows=[l for l in L[2:] if l.startswith('|')]
        ncol=rows[0].count('|')-1
        if not 2<=ncol<=4: errs.append(g+' cols')
        for r in rows:
            if r.count('|')-1!=ncol: errs.append(g+' colmismatch '+r[:40])
        if not 3<=len(rows)-2<=9: errs.append(g+' rows %d'%(len(rows)-2))
blocks.sort(key=lambda b: pos.get(re.match(r'## after=(\S+)',b).group(1),9e9))
open(d+r'\extras_tb.md','w',encoding='utf-8',newline='\n').write('\n\n'.join(blocks)+'\n')
open(d+r'\check.txt','w',encoding='utf-8').write('tables %d mindmaps %d\n'%(nt,nm)+'\n'.join(errs))
