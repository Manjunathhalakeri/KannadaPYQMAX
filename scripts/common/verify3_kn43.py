import sys,glob
SP=sys.argv[1]
for stem in ["43_d","43_e"]:
    s=open(f"{SP}/m07/src_{stem}.txt",encoding="utf-8").read().split("=== ")[1:]
    k="".join(open(f,encoding="utf-8").read() for f in sorted(glob.glob(f"{SP}/k07/src_{stem}_*.txt"))).split("=== ")[1:]
    for a,b in zip(s,k):
        if a.count("**")!=b.count("**"): print(stem,a[:5],a.count("**"),b.count("**"))
