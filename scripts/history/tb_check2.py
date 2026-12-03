import sys,re
d=sys.argv[1]
txt=open(d+'/extras_tb.md',encoding='utf-8').read()
src=open(d+'/src_H15.txt',encoding='utf-8').read()
ids=set(re.findall(r'^=== (\S+)',src,re.M))
blocks=re.split(r'^## after=',txt,flags=re.M)[1:]
seen=set();nt=nm=0;errs=[]
if '\u2014' in txt or '\u2013' in txt: errs.append('dash found')
for b in blocks:
    lines=b.strip('\n').split('\n'); gid=lines[0].strip()
    if gid not in ids: errs.append('missing '+gid)
    if gid in seen: errs.append('dup '+gid)
    seen.add(gid)
    if not lines[1].startswith('### '): errs.append('title '+gid)
    if lines[2].startswith('@mindmap'):
        nm+=1
        br=[l for l in lines[3:] if l.strip()]
        if not 3<=len(br)<=6: errs.append(f'{gid} branches {len(br)}')
        if len(lines[2].split())-1>5: errs.append(gid+' central long')
        for l in br:
            if '|' in l or not l.startswith('- '): errs.append(gid+' bad '+l[:30])
            lab,_,rest=l[2:].partition(':')
            if len(lab.split())>4: errs.append(gid+' label '+lab)
            leaves=[x.strip() for x in rest.split(';')]
            if not 1<=len(leaves)<=4: errs.append(gid+' leaves '+lab)
            for lf in leaves:
                if len(lf.split())>7: errs.append(gid+' leaf>7: '+lf)
                if ':' in lf: errs.append(gid+' colon '+lf)
    else:
        nt+=1
        tl=[l for l in lines[2:] if l.strip()]
        cols=tl[0].count('|')-1
        if not 2<=cols<=4: errs.append(gid+' cols')
        rows=tl[2:]
        if not 3<=len(rows)<=9: errs.append(f'{gid} rows {len(rows)}')
        for r in rows:
            if r.count('|')-1!=cols: errs.append(gid+' rowcols '+r[:30])
print('tables',nt,'mindmaps',nm)
open(d+'/check_tb.txt','w',encoding='utf-8').write('\n'.join(errs))
print(len(errs),'errors')

