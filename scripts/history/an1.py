import re,io
t=io.open('txt_cseX.txt',encoding='utf-8').read()
pages=re.split(r'=====PAGE (\d+)=====',t)
d={int(pages[i]):pages[i+1] for i in range(1,len(pages),2)}
print(len(d))
qs=[]
for p,x in d.items():
    for m in re.finditer(r'(?m)^(\d+)\.\s',x):
        pass
    for m in re.finditer(r'(?m)^(\d{1,4})\.\s*(.*)$',x):
        qs.append((p,int(m.group(1))))
print(len(qs))
# page of answer counts
import collections
c=collections.Counter()
for p,x in d.items():
    c[p//50]+=len(re.findall(r'(?m)^\s*Ans',x))
print(sorted(c.items()))
