import pymupdf, os
D=r"C:\Users\SCL\Downloads"
files={"ssc":"SSC_history Chapterwise .pdf","rrb":"history RRB_NTPC_CHAPTERWISE.pdf","cseA":"CSE Ancient History [+ Art & Cul] PYQs [1979 - 2024] A.pdf","cseM":"CSE Medieval History PYQs [1979 - 2024] A.pdf","cseX":"CSE Modern History PYQs.pdf","chap":"Chapterwise_history upsc&all state.pdf","y33a":"33_YEARS_UPSC_IAS_&_STATE_PCS_ANCIENT_&_MEDIVAL_HISTORY_.pdf","y33m":"33_YEARS_UPSC_IAS_&_STATE_PCS_MODERN_HISTORY_OF_INDIA_&_.pdf"}
for k,f in files.items():
    d=pymupdf.open(os.path.join(D,f))
    out=open("hist/txt_%s.txt"%k,"w",encoding="utf-8")
    for i,p in enumerate(d):
        out.write("\n\n=====PAGE %d=====\n"%(i+1)); out.write(p.get_text())
    out.close(); print(k,len(d),os.path.getsize("hist/txt_%s.txt"%k))
