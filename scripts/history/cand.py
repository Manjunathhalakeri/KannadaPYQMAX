import re,sys
sys.stdout.reconfigure(encoding='utf-8')
t=open('txt_cseM.txt',encoding='utf8').read()
pages=re.split(r'=====PAGE (\d+)=====',t)
out=[]
for i in range(1,len(pages),2):
    n=int(pages[i])
    for l in pages[i+1].split('\n'):
        m=re.match(r'^\s*(\d+)\s*\.\s*(.*)',l)
        if m: out.append((n,int(m.group(1)),m.group(2)[:70]))
        elif re.match(r'^\s*(19|20)\d\d\s*$',l) and n>3: out.append((n,'YEAR',l.strip()))
for o in out: print(*o,sep=' | ')
