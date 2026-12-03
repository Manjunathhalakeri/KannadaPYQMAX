import re,sys,glob,os
M,K=sys.argv[1:3]
for f in ['tables.md']+[os.path.basename(x) for x in sorted(glob.glob(M+'/extras_*.md'))]:
    a=open(f'{M}/{f}',encoding='utf-8').read().split('\n'); b=open(f'{K}/{f}',encoding='utf-8').read().split('\n')
    c=lambda L,p:sum(1 for l in L if l.startswith(p))
    print(f,[ (p,c(a,p),c(b,p)) for p in ('## after=','### ','|','- ','@mindmap')], 'after same',[l for l in a if l.startswith('## after=')]==[l for l in b if l.startswith('## after=')])
    # per-row columns
    ra=[l.count('|') for l in a if l.startswith('|')]; rb=[l.count('|') for l in b if l.startswith('|')]
    if ra!=rb: print(' COL MISMATCH',ra,rb)
    la=[l.count(';') for l in a if l.startswith('- ')]; lb=[l.count(';') for l in b if l.startswith('- ')]
    if la!=lb: print(' LEAF MISMATCH',la,lb)
    for l in b:
        if l.startswith('- ') and l.count(':')!=1: print(' colon count',l[:60],l.count(':'))
    if '\u2014' in '\n'.join(b): print(' emdash')
    bo=lambda L:'\n'.join(L).count('**')
    if bo(a)!=bo(b): print(' bold diff',bo(a),bo(b))
print(open(f'{K}/meta.txt',encoding='utf-8').read())
