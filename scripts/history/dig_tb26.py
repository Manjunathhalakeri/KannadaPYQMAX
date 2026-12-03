import re,sys
src=sys.argv[1]; out=sys.argv[2]
L=open(src,encoding='utf-8').read().split('\n')
o=[];cur=None
def eng(s): return ' / '.join(re.findall(r'\(([^()]*[A-Za-z][^()]*)\)',s))
i=0
for k,l in enumerate(L):
    if l.startswith('### '): o.append(l[:60]); continue
    if l.startswith('=== '):
        g=l[4:].split('|')[0].strip(); stem=L[k+1]
        ans=''; 
        for m in range(k+1,min(k+20,len(L))):
            if L[m].startswith('ANS:'): ans=L[m][4:].strip(); break
        yrs=''
        for m in range(k+1,min(k+20,len(L))):
            if L[m].startswith('E:'): yrs=','.join(sorted(set(re.findall(r'1[89]\d\d',L[m])))); break
        e=eng(stem); a=eng(ans) or ans
        o.append(f"{g}|{e[:110]}|{re.sub(r'[^ -~]','',ans)[:5]}{a[:50]}|{yrs[:40]}")
open(out,'w',encoding='utf-8').write('\n'.join(o))
