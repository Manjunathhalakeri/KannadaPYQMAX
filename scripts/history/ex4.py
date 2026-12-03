import pymupdf,collections,re
d=pymupdf.open(r"C:\Users\SCL\Downloads\SSC_history Chapterwise .pdf")
sz=collections.Counter()
big=[]
for i,p in enumerate(d):
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            for s in l["spans"]:
                t=re.sub("[\u200b]","",s["text"]).strip()
                if not t: continue
                sz[round(s["size"],1)]+=len(t)
                if s["size"]>10.5: big.append((i+1,round(s["size"],1),s["font"],t[:60], [round(x) for x in s["bbox"]]))
print(sz.most_common(8))
for x in big: print(x)
