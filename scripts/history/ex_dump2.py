import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\33_YEARS_UPSC_IAS_&_STATE_PCS_MODERN_HISTORY_OF_INDIA_&_.pdf")
pn=int(sys.argv[1]); y0=float(sys.argv[2]); y1=float(sys.argv[3]); x0=float(sys.argv[4]); x1=float(sys.argv[5])
for b in d[pn-1].get_text("dict")["blocks"]:
    for l in b.get("lines",[]):
        if not(y0<=l["bbox"][1]<=y1 and x0<=l["bbox"][0]<x1): continue
        print(round(l["bbox"][0]),round(l["bbox"][1]),[("T" if s["font"].startswith("Times") else "H",s["text"]) for s in l["spans"]])
