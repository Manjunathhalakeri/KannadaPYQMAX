import re
t=open('txt_cseM.txt',encoding='utf8').read()
pages=re.split(r'=====PAGE (\d+)=====',t)
res=[]
for i in range(1,len(pages),2):
    n=int(pages[i]);b=pages[i+1]
    na=len(re.findall(r'^\s*Ans',b,re.M)); nq=len(re.findall(r'^\s*\d+\.\s',b,re.M)); nA=len(re.findall(r'^\s*A\.\s',b,re.M))
    res.append((n,len(b),na,nq,nA))
print(len(res))
for r in res: print(r)
