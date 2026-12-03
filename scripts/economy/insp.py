import pymupdf, sys, glob, re
sys.stdout.reconfigure(encoding="utf-8")
for f in glob.glob(r"E:\New folder (7)\*.pdf"):
    d = pymupdf.open(f)
    n = len(d)
    txt = "".join(d[i].get_text() for i in range(min(n, 6)))
    dev = len(re.findall(r"[\u0900-\u097F]", txt)); kn = len(re.findall(r"[\u0C80-\u0CFF]", txt)); asc = len(re.findall(r"[A-Za-z]", txt))
    fonts = set()
    for i in range(min(n, 3)):
        for ft in d[i].get_fonts(): fonts.add(ft[3])
    print(f.split("\\")[-1][:50], "| pages", n, "| first6 chars", len(txt), "dev", dev, "kn", kn, "lat", asc, "| fonts", list(fonts)[:4])
    print("   ", repr(txt[:200]))
