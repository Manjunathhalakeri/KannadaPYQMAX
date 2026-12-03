import re, sys, glob, os
SP = r"C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad"
stem = "src_174_a"
pref = ["=== ", "ANS: ", "E: ", "T: ", "I: ", "S: ", "### ", "## "]
asc = re.compile(r"\((?:[\x20-\x27\x2a-\x7e]|\([\x20-\x27\x2a-\x7e]*\))*\)")
def strip(s):
    prev = None
    while prev != s:
        prev = s
        s = asc.sub("", s)
    return re.sub(r"\s+", "", s)
tot_new = 0
for old in sorted(glob.glob(os.path.join(SP, "parts17k", stem + "_*.txt"))):
    new = os.path.join(SP, "parts17kb", os.path.basename(old))
    a = open(old, encoding="utf-8").read().split("\n")
    b = open(new, encoding="utf-8").read().split("\n")
    print(os.path.basename(old), len(a), len(b))
    def counts(L):
        c = {p: sum(1 for x in L if x.startswith(p)) for p in pref}
        c["opt"] = sum(1 for x in L if re.match(r"\([A-D]\) ", x))
        return c
    ca, cb = counts(a), counts(b)
    print(" counts equal:", ca == cb, cb)
    # header identical
    ha = [x for x in a if x.startswith("=== ")]; hb = [x for x in b if x.startswith("=== ")]
    print(" headers identical:", ha == hb)
    # ANS check
    opts = {}
    for x in b:
        if x.startswith("=== "): opts = {}
        m = re.match(r"\(([A-D])\) (.*)$", x)
        if m: opts[m.group(1)] = m.group(2)
        m = re.match(r"ANS: \(([A-D])\) (.*)$", x)
        if m and opts.get(m.group(1)) != m.group(2):
            print(" ANS MISMATCH:", x)
    # line by line stripped compare
    if len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            if strip(x) != strip(y):
                print(" DIFF line", i + 1)
    # bad brackets
    txt = "\n".join(b)
    for m in re.finditer(r"\(([A-D])\)", txt):
        ls = txt.rfind("\n", 0, m.start()) + 1
        if not (m.start() == ls or txt[ls:m.start()] == "ANS: "):
            print(" BAD single-letter bracket at", m.start())
    if "[" in txt or "\u2014" in txt: print(" square bracket or em-dash present")
    na = len(re.findall(r"\([^()]*[A-Za-z]{2}", "\n".join(a)))
    nb = len(re.findall(r"\([^()]*[A-Za-z]{2}", txt))
    tot_new += nb - na
print("approx brackets added:", tot_new)
