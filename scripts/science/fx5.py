import json,io,os,collections,re
lab=json.load(open('fx/labels.json')); d=json.load(open('fx_cand.json')); book=d['book']
BORDER_CALC={'G08869','G08960','G08160','G08170','G07398','G10142','G08603','G09176','G08970','G16592','G04429'}
drop={i for i,(l,_) in lab.items() if l=='CALC'} | BORDER_CALC
# repeat (SEE) pairs: treat as the same question
pairs=[]
for c in book:
    p='book/%s/dd.txt'%c
    if os.path.exists(p):
        for l in io.open(p,encoding='utf-8-sig'):
            x=[y.strip() for y in l.split('|')]
            if x[0]=='SEE' and len(x)>=3: pairs.append((x[1],x[2]))
allids={i for c in book for i in book[c]}
ch=True; added=0
while ch:
    ch=False
    for a,b in pairs:
        if (a in drop)!=(b in drop):
            for z in (a,b):
                if z in allids and z not in drop: drop.add(z); added+=1; ch=True
print('closure added',added)
os.makedirs('fx',exist_ok=True)
rep={}; tot_before=0
for c in book:
    ids=book[c]; ds=[i for i in ids if i in drop]
    io.open('fx/drop_%s.txt'%c,'w',encoding='utf-8').write('\n'.join(ds)+('\n' if ds else ''))
    rep[c]={'before':len(ids),'removed':len(ds),'nums':[ids.index(i)+1 for i in ds],'ids':ds}
json.dump(rep,open('fx/report.json','w'))
phys=[c for c in rep if c<='S06']; chem=[c for c in rep if c>='S07']
for c in rep: print(c,rep[c]['before'],'removed',rep[c]['removed'])
print('Physics removed',sum(rep[c]['removed'] for c in phys),'Chemistry removed',sum(rep[c]['removed'] for c in chem))
