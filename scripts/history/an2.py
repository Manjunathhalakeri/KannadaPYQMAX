import re,io,collections
t=io.open('txt_cseX.txt',encoding='utf-8').read()
L=t.split('\n')
c=collections.Counter()
for l in L:
    if re.match(r'^\s*(CSE|UPSC|IAS|PRELIM|Year)',l,re.I) and len(l)<40: c[l.strip()]+=1
print(c.most_common(60))
c2=collections.Counter()
for l in L:
    for m in re.finditer(r'\[[^\]]{1,15}\]',l):
        c2[m.group(0)]+=1
print(sorted(c2.items(), key=lambda x:-x[1])[:100])
