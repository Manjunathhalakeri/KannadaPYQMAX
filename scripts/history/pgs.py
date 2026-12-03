import re,sys
t=open(sys.argv[1],encoding='utf8').read()
pages=re.split(r'=====PAGE (\d+)=====',t)
for i in range(1,len(pages),2):
    n=int(pages[i]); L=[l for l in pages[i+1].split('\n') if l.strip()]
    if n<=14 or n%20==0 or n>205:
        print(n,'HEAD',L[:3],'TAIL',L[-4:], len(L))
