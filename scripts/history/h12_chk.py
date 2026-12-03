import sys,re
src=open(sys.argv[1],encoding='utf-8').read(); md=open(sys.argv[2],encoding='utf-8').read()
gids=set(re.findall(r'^=== (\S+)',src,re.M))
blocks=re.split(r'^## after=',md,flags=re.M)[1:]
seen=set(); nt=nm=0; out=[]
for b in blocks:
    L=b.strip('\n').split('\n'); g=L[0].strip()
    if g not in gids: out.append('MISSING '+g)
    if g in seen: out.append('DUP '+g)
    seen.add(g)
    if not L[1].startswith('### '): out.append('NOTITLE '+g)
    body=[l for l in L[2:] if l.strip()]
    if body[0].startswith('@mindmap'):
        nm+=1
        c=body[0][9:]
        if len(c.split())>5: out.append(f'CENTER {g} {len(c.split())}')
        br=body[1:]
        if not 3<=len(br)<=6: out.append(f'NBR {g} {len(br)}')
        for x in br:
            if '|' in x: out.append('PIPE '+g)
            lab,_,rest=x[2:].partition(':')
            if len(lab.split())>4: out.append(f'LAB {g} {lab}')
            lv=[s.strip() for s in rest.split(';')]
            if not 1<=len(lv)<=4: out.append(f'NLEAF {g} {lab} {len(lv)}')
            for s in lv:
                if len(s.split())>7: out.append(f'LEAF {g} {len(s.split())} {s}')
                if ':' in s: out.append(f'COLON {g} {s}')
    else:
        nt+=1
        rows=[l for l in body if l.startswith('|')]
        nc=len(rows[0].strip('|').split('|'))
        if not 2<=nc<=4: out.append(f'NCOL {g}')
        dr=rows[2:]
        if not 3<=len(dr)<=9: out.append(f'NROW {g} {len(dr)}')
        for r in rows:
            if len(r.strip().strip('|').split('|'))!=nc: out.append(f'COLMISMATCH {g} {r[:40]}')
if '\u2014' in md or '\u2013' in md: out.append('DASH')
out.append(f'tables={nt} mindmaps={nm}')
open(sys.argv[3],'w',encoding='utf-8').write('\n'.join(out))
