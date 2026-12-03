import sys,glob
sys.stdout.reconfigure(encoding='utf-8')
SP=sys.argv[1]
def cat(s): return ''.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob(f'{SP}/k20/src_{s}_[0-9][0-9].txt'))).split('\n')
for s,ns in (('202_a',[32,118]),('202_b',[158,205])):
    k=cat(s); m=open(f'{SP}/m20/src_{s}.txt',encoding='utf-8').read().split('\n')
    for n in ns: print(s,n); print(m[n-1]); print(k[n-1]); print()
