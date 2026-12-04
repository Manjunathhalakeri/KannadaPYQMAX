import io, re, os, glob
os.chdir(r"E:\History_Kannada_Book\work\\comp")
os.makedirs("au_enin", exist_ok=True); os.makedirs("au_en_raw", exist_ok=True); os.makedirs("au_en", exist_ok=True); os.makedirs("au_en_launched", exist_ok=True)
tot = kept = 0; empty = []
for f in sorted(glob.glob("au/out_C*_*.txt")):
    b = os.path.basename(f)[4:-4]; ch = b.split("_")[0]
    drop = set()
    txt = io.open(f, encoding="utf-8-sig").read()
    blks = [x.strip("\n") for x in re.split(r"\n(?====\s)", "\n" + txt) if x.strip()]
    keep = [x for x in blks if not (re.match(r"^=== (G\d{5}) \|", x) and re.match(r"^=== (G\d{5})", x).group(1) in drop)]
    tot += len(blks); kept += len(keep)
    if keep: io.open("au_enin/out_%s.txt" % b, "w", encoding="utf-8").write("\n\n".join(keep) + "\n")
    else: empty.append(b)
print("entries", tot, "to translate", kept, "files fully dropped", empty)

