import sys,glob,re
SP=sys.argv[1]
for stem in ["43_b","43_c","43_d","43_e"]:
    s=open(f"{SP}/m07/src_{stem}.txt",encoding="utf-8").read()
    k="".join(open(f,encoding="utf-8").read() for f in sorted(glob.glob(f"{SP}/k07/src_{stem}_*.txt")))
    for tok in ["**","!!","Q{{"]:
        print(stem,tok,s.count(tok),k.count(tok))
    print(stem,"endblank",k.endswith("\n\n"))
