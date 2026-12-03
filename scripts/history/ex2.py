import pymupdf,re,json
d=pymupdf.open(r"C:\Users\SCL\Downloads\SSC_history Chapterwise .pdf")
def cl(line):
    line=line.replace("\u200b\u200b"," ").replace("\u200b \u200b"," ")
    line=re.sub(r"[\u200b\u200c\u200d\ufeff]","",line)
    return re.sub(r"\s+"," ",line).strip()
def fixq(s):
    if "\ufffd" not in s: return s
    s=re.sub(r"(?<=\w)\ufffd(?=\w)","'",s)
    s=s.replace(" \ufffd "," - ")
    # opening: after space/start/( ; closing otherwise
    out=[];
    for i,ch in enumerate(s):
        if ch=="\ufffd":
            prev=s[i-1] if i>0 else " "
            out.append("\u201c" if prev in " (" else "\u201d")
        else: out.append(ch)
    return "".join(out)
pages=[]
for i,p in enumerate(d):
    ls=[]
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            y=l["bbox"][1]
            if y<22 or y>765: continue
            sp=[s for s in l["spans"] if s["size"]<11 or not s["text"].replace("\u200b","").strip()]
            t=cl("".join(s["text"] for s in sp))
            if t: ls.append(fixq(t))
    pages.append(ls)
json.dump(pages,open("pages_ssc.json","w",encoding="utf-8"),ensure_ascii=False)
print(sum(len(x) for x in pages))
for i in (0,37,62): print(pages[i][:12])
