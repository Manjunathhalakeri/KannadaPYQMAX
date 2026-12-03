import re, glob, collections
tot=0; short=collections.Counter(); n=0; starts=collections.Counter()
for f in glob.glob("ch*_k2_3.html"):
    t=open(f,encoding="utf-8").read()
    for ul in re.findall(r'<ul class="bl">(.*?)</ul>', t, re.S):
        n+=1
        for li in re.findall(r"<li>(.*?)</li>", ul, re.S):
            tot+=1
            plain=re.sub(r"<[^>]+>","",li).strip()
            if len(plain)<14: short[plain]+=1
            starts[plain[:3]]+=1
print("bullet lists",n,"bullets",tot)
print("very short bullets:", short.most_common(12))
print([ (k,v) for k,v in starts.most_common(8)])
