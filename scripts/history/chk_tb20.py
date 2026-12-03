import re,sys
src=open(sys.argv[1],encoding='utf-8').read(); ex=open(sys.argv[2],encoding='utf-8').read()
ids=set(re.findall(r'^=== (\S+)',src,re.M)); a=re.findall(r'^## after=(\S+)',ex,re.M)
print('blocks',len(a),'missing',[x for x in a if x not in ids],'dups',[x for x in set(a) if a.count(x)>1])
print('tables',ex.count('|---'),'mindmaps',ex.count('@mindmap'))
print('emdash','\u2014' in ex or '\u2013' in ex)
for blk in ex.split('## after=')[1:]:
  L=blk.strip().split('\n')
  if any(l.startswith('@mindmap') for l in L):
    br=[l for l in L if l.startswith('- ')]
    if not 3<=len(br)<=6: print('branches',L[0],len(br))
    if '|' in blk: print('pipe',L[0])
    for b in br:
      lab,_,lv=b[2:].partition(':'); leaves=[x.strip() for x in lv.split(';')]
      if len(lab.split())>4 or not 1<=len(leaves)<=4 or any(len(x.split())>7 for x in leaves): print('bad',L[0],b)
  else:
    rows=[l for l in L if l.startswith('|')]; n=len(rows)-2; cols={l.count('|')-1 for l in rows}
    if not 3<=n<=9 or len(cols)!=1 or not 2<=list(cols)[0]<=4: print('tbl',L[0],n,cols)