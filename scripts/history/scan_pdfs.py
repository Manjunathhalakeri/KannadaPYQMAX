import pymupdf, os, hashlib, sys
D=r"C:\Users\SCL\Downloads"
files=["Medieval History-1 (2) (1).pdf","SSC_history Chapterwise .pdf","Medieval History-1 (2).pdf","history RRB_NTPC_CHAPTERWISE.pdf","CSE Ancient History [+ Art & Cul] PYQs [1979 - 2024] A.pdf","CSE Medieval History PYQs [1979 - 2024] A.pdf","CSE Modern History PYQs.pdf","Ancient History.pdf","Modern History (2).pdf","Chapterwise_history upsc&all state.pdf","33_YEARS_UPSC_IAS_&_STATE_PCS_ANCIENT_&_MEDIVAL_HISTORY_.pdf","33_YEARS_UPSC_IAS_&_STATE_PCS_MODERN_HISTORY_OF_INDIA_&_.pdf","\u0cac\u0ccd\u0cb0\u0cb9\u0ccd\u0cae\u0cb8\u0ccd\u0ca4\u0ccd\u0cb0 \u0c87\u0ca4\u0cbf\u0cb9\u0cbe\u0cb8.pdf"]
for i,f in enumerate(files):
    p=os.path.join(D,f)
    try:
        h=hashlib.md5(open(p,"rb").read(4000000)).hexdigest()[:8]
        d=pymupdf.open(p); n=len(d)
        sample=range(min(n,15))
        txt=sum(len(d[k].get_text()) for k in sample)
        imgs=sum(len(d[k].get_images()) for k in sample)
        print(i, f[:46].encode("ascii","replace").decode(), "| pages",n,"| text chars first15",txt,"| imgs first15",imgs,"| md5(4MB)",h,"|",round(d[0].rect.width),"x",round(d[0].rect.height), flush=True)
        d.close()
    except Exception as e:
        print(i, "ERR", repr(e)[:80], flush=True)
