import re,io,json
d=json.load(open('fx_cand.json'))
book=d['book']
import glob
src={}
for f in glob.glob('au/in_S0[1-9]_*.txt'):
    t=io.open(f,encoding='utf-8').read()
    for b in re.split(r'\n(?==== )',t):
        m=re.match(r'=== (\w+) \| ',b)
        if m: src[m.group(1)]=b
wide={}
for c,ids in book.items():
    for i in ids:
        b=src[i]; q=b.split('SRC:')[0]
        stem=q.split('Q:',1)[1] if 'Q:' in q else q
        stem2=re.sub(r'\b(1[89]\d\d|20[0-3]\d)\b','',stem)
        stem2=re.sub(r'\b\w*\d\w*(?=\s*(shift|cbt))','',stem2,flags=re.I)
        dig=re.search(r'\d',stem2)
        words=re.search(r'\b(doubled|halved|tripled|twice|thrice|half|times|percent|per cent|ratio|how much|how many|calculate|find the|evaluate|compute|determine)\b',stem,re.I)
        sol=re.search(r'(substitut|\d\s*[×÷*]\s*\d|=\s*\d)',b.split('SRC:',1)[1] if 'SRC:' in b else '')
        if dig or words or sol: wide[i]=c
print('wide',len(wide))
d['wide']=wide
json.dump(d,open('fx_cand.json','w'))
