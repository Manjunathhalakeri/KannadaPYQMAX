import io,sys
sys.stdout.reconfigure(encoding="utf-8")
SP=sys.argv[1]
for f in ['tables.md','extras_3132.md','extras_3334.md']:
    a=io.open(f'{SP}/m06/{f}',encoding='utf-8').read().split('\n'); b=io.open(f'{SP}/k06/{f}',encoding='utf-8').read().split('\n')
    c=lambda L:(sum(l.startswith('## after=') for l in L),sum(l.startswith('|') for l in L),sum(l.startswith('- ') for l in L),sum(l.startswith('@mindmap') for l in L))
    print(f,c(a),c(b),[l for l in a if l.startswith('## after=')]==[l for l in b if l.startswith('## after=')])
    for x,y in zip([l for l in a if l.startswith('|')],[l for l in b if l.startswith('|')]):
        if x.count('|')!=y.count('|'): print(' pipe mismatch',y[:60])
    for x,y in zip([l for l in a if l.startswith('- ')],[l for l in b if l.startswith('- ')]):
        if x.count(';')!=y.count(';') or x.count(':')!=y.count(':'): print(' branch mismatch',y[:60])
    for l in b:
        if '—' in l: print('dash')
m=io.open(f'{SP}/k06/meta.txt',encoding='utf-8').read().split('\n'); print(len([l for l in m if l]))
