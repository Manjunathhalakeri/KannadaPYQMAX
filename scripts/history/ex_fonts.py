import pymupdf,collections,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\33_YEARS_UPSC_IAS_&_STATE_PCS_MODERN_HISTORY_OF_INDIA_&_.pdf")
print(len(d))
for pn in (19,20,100,300,560):
    c=collections.Counter()
    for b in d[pn].get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            for s in l["spans"]:
                c[(s["font"],round(s["size"],1))]+=len(s["text"])
    print(pn+1,c.most_common(10))
