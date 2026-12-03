import pymupdf, io, re
S = {"upsc2212": r"E:\New folder (7)\2212_INDIAN_ECONOMY_&_SOCIAL_DEVELOPMENT_General_Studies_Chapter.pdf",
     "ntpc": r"E:\New folder (7)\economy RRB_NTPC.pdf",
     "upsc": r"E:\New folder (7)\economy_Chapterwise_upsc&all state.pdf",
     "ssc": r"E:\New folder (7)\SSC_economy chapterwise.pdf"}
for k, f in S.items():
    d = pymupdf.open(f)
    with io.open("txt_%s.txt" % k, "w", encoding="utf-8") as o:
        for i, p in enumerate(d):
            o.write("\n=====PAGE %d=====\n" % (i + 1)); o.write(p.get_text().replace("\u200b", ""))
    print(k, len(d))
