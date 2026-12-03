import re,glob,sys
SP=sys.argv[1]
def ents(L):
    out=[];cur=None
    for l in L:
        if l.startswith('=== '): cur=[l];out.append(cur)
        elif cur is not None: cur.append(l)
    return out
for s in 'abc':
    src=open(f'{SP}/m15/src_154_{s}.txt',encoding='utf-8').read().split('\n')
    kl=''.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob(f'{SP}/k15/src_154_{s}_[0-9][0-9].txt'))).split('\n')
    for x,y in zip(ents(src),ents(kl)):
        for a,b in zip(x,y):
            if a.count('**')!=b.count('**'):
                print(x[0][:10],a.count('**'),b.count('**'))
                print(' EN:',a.encode('unicode_escape').decode()[:1200])
                print(' KN:',b.encode('unicode_escape').decode()[:60],'...',[m for m in re.findall(r'\*\*',b)].__len__())
