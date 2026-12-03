import re,glob,sys
SP=sys.argv[1]
for stem in ["42_b","42_c","42_d","43_a"]:
    src=open(f"{SP}/m07/src_{stem}.txt",encoding="utf-8").read()
    kn="".join(open(f,encoding="utf-8").read() for f in sorted(glob.glob(f"{SP}/k07/src_{stem}_*.txt")))
    def parse(t):
        d={};cur=None
        for ln in t.split("\n"):
            if ln.startswith("=== "): cur=ln.split()[1]; d[cur]={}
            elif cur and ln[:2] in("E:","T:","S:"):
                d[cur].setdefault(ln[0],[]).append(ln.count("**")//2)
        return d
    a,b=parse(src),parse(kn)
    for k in a:
        if a[k]!=b[k]: print(stem,k,a[k],b[k])
    print(stem, kn.endswith("\n\n"), kn.count("\n\n\n"))
