import re,glob,io,json,os
chs=['S%02d'%i for i in range(1,10)]
book={}
for c in chs:
    t=io.open('book/%s/q_%s.md'%(c,c),encoding='utf-8').read()
    ids=[]
    for m in re.finditer(r"\*\*Q\{\{([A-Z0-9]+)\}\}\.\*\*",t):
        if m.group(1) not in ids: ids.append(m.group(1))
    dd=set()
    p='book/%s/dd.txt'%c
    if os.path.exists(p):
        for l in io.open(p,encoding='utf-8-sig'):
            x=[y.strip() for y in l.split('|')]
            if x[0]=='REMOVE' and len(x)>=3: dd.add(x[1])
    ids=[i for i in ids if i not in dd]
    book[c]=ids
src={}
for f in glob.glob('au/in_S0[1-9]_*.txt'):
    t=io.open(f,encoding='utf-8').read()
    for b in re.split(r'\n(?==== )',t):
        m=re.match(r'=== (\w+) \| (.*?) \| (\w) \| ',b)
        if m: src[m.group(1)]=b
cand={};miss=0
for c in chs:
    for i in book[c]:
        b=src.get(i)
        if b is None: miss+=1; continue
        q=b.split('SRC:')[0]
        s=b.split('SRC:',1)[1] if 'SRC:' in b else ''
        stem=q.split('Q:',1)[1] if 'Q:' in q else q
        hasnum=len(re.findall(r'\d',stem))>=1
        calcw=re.search(r'\b(calculate|find|how much|how many|what is the (value|speed|velocity|force|work|power|energy|resistance|current|voltage|pressure|density|mass|number|molarity|percentage)|determine|compute|evaluate)\b',stem,re.I)
        subst=re.search(r'(substitut|=\s*[\d(][^=]*[×x*/÷+-][^=]*=|\d\s*[×x*÷]\s*\d)',s)
        score=(1 if hasnum else 0)+(1 if calcw else 0)+(1 if subst else 0)
        if (hasnum and subst) or (calcw and hasnum): cand[i]=c
print({c:len(book[c]) for c in chs}, 'total',sum(len(v) for v in book.values()),'missing src',miss,'cand',len(cand))
json.dump({'book':book,'cand':cand},open('fx_cand.json','w'))
