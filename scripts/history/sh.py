import sys; sys.stdout.reconfigure(encoding='utf-8')
import re,sys
t=open('txt_cseM.txt',encoding='utf8').read()
pages=re.split(r'=====PAGE (\d+)=====',t)
d={int(pages[i]):pages[i+1] for i in range(1,len(pages),2)}
for n in map(int,sys.argv[1:]): print('#####',n); print(d[n])

