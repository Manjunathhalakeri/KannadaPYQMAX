import re
t=open(r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\txt_chap.txt',encoding='utf8').read()
parts=re.split(r'=====PAGE (\d+)=====',t)
KEY=re.compile(r'^(?:\d+\.?\s*\([a-dA-D]\)\s*)+$')
for i in range(1,len(parts),2):
    L=[l.strip() for l in parts[i+1].split('\n') if l.strip()]
    ks=[j for j,l in enumerate(L) if KEY.match(l)]
    if ks:
        last=ks[-1]
        rest=[l for l in L[last+1:] if l not in ('Objective GENERAL STUDIES','14000+Q') and not re.match(r'^[A-Z ,&]+$',l) and not l.isdigit()]
        if rest: print(parts[i],len(rest),rest[:5])
