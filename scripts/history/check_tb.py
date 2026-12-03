import sys,re
d=sys.argv[1]
src=open(d+'/src_H34.txt',encoding='utf-8').read()
ids=set(re.findall(r'^=== (H\d+)',src,re.M))
t=open(d+'/extras_tb.md',encoding='utf-8').read()
blocks=re.split(r'^## after=',t,flags=re.M)[1:]
seen=set();nt=nm=0;out=[]
for b in blocks:
  L=b.strip('\n').split('\n'); g=L[0].strip()
  if g not in ids: out.append('MISSING '+g)
  if g in seen: out.append('DUP '+g)
  seen.add(g)
  if '\u2014' in b or '\u2013' in b: out.append('DASH '+g)
  if any(l.startswith('@mindmap') for l in L):
    nm+=1
    br=[l for l in L if l.startswith('- ')]
    if not 3<=len(br)<=6: out.append('BR '+g)
    if '|' in b: out.append('PIPE '+g)
    for l in br:
      lab,leaves=l[2:].split(':',1)
      if len(lab.split())>4: out.append('LAB '+g+' '+lab)
      lv=leaves.split(';')
      if not 1<=len(lv)<=4: out.append('NLEAF '+g)
      for x in lv:
        if len(x.split())>7: out.append('LEAF '+g+' '+x)
  else:
    nt+=1
    rows=[l for l in L if l.startswith('|')]
    nc=rows[0].count('|')-1
    if not 2<=nc<=4: out.append('COLS '+g)
    if any(r.count('|')-1!=nc for r in rows): out.append('ROWCOL '+g)
    if not 3<=len(rows)-2<=9: out.append('ROWS %s %d'%(g,len(rows)-2))
open(d+'/check_tb.txt','w',encoding='utf-8').write('\n'.join(out)+'\nTABLES %d MINDMAPS %d\n'%(nt,nm))
