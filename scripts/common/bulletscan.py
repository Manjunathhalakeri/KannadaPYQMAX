import re, glob, collections, random
# reuse parsing: read Core Concept paragraphs from the Kannada a_*.md
paras=[]
for d in ["k07","k13","k19","k25","k03","parts17mk"]:
    for f in glob.glob(d+"/a_*.md"):
        t=open(f,encoding="utf-8-sig").read()
        for b in re.split(r"(?m)^(?=\*\*Q\{\{[A-Z0-9]+\}\}\. Correct Answer)", t):
            m=re.search(r"\*\*Core Concept \(Deep Dive\):\*\*\s*(.*?)(?=\n\*\*[A-Z][^*]+:\*\*|\n#{2,3} |\Z)", b, re.S)
            if m:
                for p in re.split(r"\n\s*\n", m.group(1).strip()):
                    if p.strip(): paras.append(p.strip())
print(len(paras), sum(len(p) for p in paras)//len(paras))
pat=collections.Counter()
starts=collections.Counter()
for p in paras:
    sents=re.split(r"(?<=[.;:।])\s+", p)
    for s in sents:
        m=re.match(r"(ಹೇಳಿಕೆ\s*\d|ಜೋಡಿ\s*[\dA-D]|ಅಂಶ\s*\d|ಆಯ್ಕೆ|\([a-dA-D]\)|[1-9][.)]|\(?[ivx]+[.)]|ಕಾಲಮ್|ಪಟ್ಟಿ|ವಿಧಿ \d+)", s)
        if m: starts[m.group(1)[:6]]+=1
print(starts.most_common(15))
multi=[p for p in paras if len(re.findall(r"(?:^|\s)ಹೇಳಿಕೆ\s*\d", p))>=2]
print("paras with >=2 'ಹೇಳಿಕೆ N':", len(multi), "of", len(paras))
long=[p for p in paras if len(p)>500]
print("long >500:", len(long))
random.seed(5)
for p in random.sample(long,3): print("-----\n",p[:900])
