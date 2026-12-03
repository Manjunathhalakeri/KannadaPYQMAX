import sys,re
SP=sys.argv[1]
for n in ["tables.md","extras_2122.md","extras_232425.md"]:
    s=open(f"{SP}/m05/{n}",encoding="utf-8").read().split("\n"); k=open(f"{SP}/k05/{n}",encoding="utf-8").read().split("\n")
    f=lambda L:(sum(l.startswith("## after=") for l in L),sum(l.startswith("|") for l in L),sum(l.startswith("- ") for l in L),sum(l.startswith("@mindmap") for l in L),sum(l.startswith("### ") for l in L))
    print(n,f(s),f(k),f(s)==f(k))
    print(" after same",[l for l in s if l.startswith("## after=")]==[l for l in k if l.startswith("## after=")])
    # per-line checks
    for a,b in zip([l for l in s if l.startswith("|")],[l for l in k if l.startswith("|")]):
        if a.count("|")!=b.count("|"): print(" COL MISMATCH",b[:60])
        if a.count("**")!=b.count("**"): print(" BOLD",b[:60])
    for a,b in zip([l for l in s if l.startswith("- ")],[l for l in k if l.startswith("- ")]):
        if a.count(";")!=b.count(";"): print(" SEMI",b[:60])
        if b.count(":")!=1 and not (b.count(":")>=1): print(" COLON",b[:60])
        # label has no colon: first ':' position ; check count of ':' in b equals a
        if a.count(":")!=b.count(":"): print(" COLONCOUNT",a.count(":"),b.count(":"),b[:70])
        if "|" in b: print(" PIPE")
    if "—" in "\n".join(k): print(" EMDASH")
m=open(f"{SP}/k05/meta.txt",encoding="utf-8").read().split("\n")
print(len([l for l in m if l]),[l[:6] for l in m if l])
