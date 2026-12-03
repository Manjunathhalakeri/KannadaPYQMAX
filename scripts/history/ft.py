import re,sys,collections
t=open(sys.argv[1],encoding='utf8').read()
pages=re.split(r'=====PAGE (\d+)=====',t)
c=collections.Counter()
for i in range(1,len(pages),2):
    L=[l.strip() for l in pages[i+1].split('\n') if l.strip()]
    for l in L[:3]+L[-8:]:
        if not re.match(r'^(\d+\. \(|\([a-d]\))',l): c[l]+=1
print([x for x in c.most_common(60) if x[1]>=3])
# lines with heading-like short title-case between questions
