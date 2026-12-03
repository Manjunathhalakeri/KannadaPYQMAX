import pymupdf,sys
d=pymupdf.open(r"C:\Users\SCL\Downloads\33_YEARS_UPSC_IAS_&_STATE_PCS_MODERN_HISTORY_OF_INDIA_&_.pdf")
for pn in map(int,sys.argv[1:]):
    print("=====PAGE",pn)
    for b in d[pn-1].get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            out=""
            for s in l["spans"]:
                t=s["text"]
                if s["font"].startswith("Times"):
                    out+=("<B>" if "Bold" in s["font"] else "")+t+("</B>" if "Bold" in s["font"] else "")
                else: out+="[H]"
            print(round(l["bbox"][0]),round(l["bbox"][1]),"|",out)
