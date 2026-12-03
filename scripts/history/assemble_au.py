import json, os, re, sys, glob, subprocess
# usage: assemble_au.py Hxx  -> hist/book/Hxx/{src_Hxx.txt, dd.txt, meta.txt, q_/a_/points_ via conv.py}
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H); os.chdir(H)
ch = sys.argv[1]; num = int(ch[1:])
od = json.load(open("au/order_%s.json" % ch, encoding="utf-8"))
topics = {int(k): v for k, v in od["topics"].items()}
sub = od["sub"]; order = od["order"]; see = od["see"]
ents = {}
for f in sorted(glob.glob("au/out_%s_*.txt" % ch)):
    cur = None; buf = []
    for ln in open(f, encoding="utf-8-sig").read().splitlines():
        m = re.match(r"^=== (H\d+) \|", ln)
        if m:
            if cur: ents[cur] = "\n".join(buf).rstrip()
            cur = m.group(1); buf = [ln]
        elif cur is not None: buf.append(ln)
    if cur: ents[cur] = "\n".join(buf).rstrip()
drop = set()
for f in glob.glob("au/flags_%s_*.txt" % ch):
    for ln in open(f, encoding="utf-8-sig").read().splitlines():
        p = [x.strip() for x in ln.split("|")]
        if len(p) >= 2 and p[1] == "DROP": drop.add(p[0])
out = []; cnt = 0; lastsub = None; missing = []
for g in order:
    if g in drop: continue
    if g not in ents: missing.append(g); continue
    s = sub.get(g, 1)
    if s != lastsub:
        t = topics.get(s, ("", ""))
        out.append("### %d.%d %s (%s)\n" % (num, s, t[0], t[1])); lastsub = s
    out.append(ents[g] + "\n"); cnt += 1
bd = "book/%s" % ch; os.makedirs(bd, exist_ok=True)
for f in glob.glob(bd + "/src_*.txt"): os.remove(f)
open(bd + "/src_%s.txt" % ch, "w", encoding="utf-8").write("\n".join(out))
present = set(ents) - drop
with open(bd + "/dd.txt", "w", encoding="utf-8") as f:
    for g, t in see.items():
        if g in present and t in present: f.write("SEE | %s | %s | repeat\n" % (g, t))
chs = {l.split("|")[0].strip(): l.split("|") for l in open("chapters.txt", encoding="utf-8").read().splitlines() if "|" in l}
tt = chs[ch][1].strip()
m = re.match(r"(.*)\((.*)\)\s*$", tt)
kn, en = (m.group(1).strip(), m.group(2).strip()) if m else (tt, "")
open(bd + "/meta.txt", "w", encoding="utf-8").write(
    "title=ಅಧ್ಯಾಯ %d: %s (%s)\nsub=UPSC CSE, CDS, NDA, CAPF, SSC, RRB, ರಾಜ್ಯ ಲೋಕಸೇವಾ ಆಯೋಗಗಳು ಮತ್ತು KPSC/KSP/KEA (ಕರ್ನಾಟಕ) ಪರೀಕ್ಷೆಗಳ ಹಿಂದಿನ ವರ್ಷಗಳ ಪ್ರಶ್ನೆಗಳನ್ನು ಅಧ್ಯಾಯವಾರು ಸಂಗ್ರಹಿಸಲಾಗಿದೆ. ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳನ್ನು [ಮಾದರಿ] ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ. ಎಲ್ಲ ಪ್ರಶ್ನೆಗಳ ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳನ್ನು ಪ್ರಶ್ನೆಗಳ ವಿಭಾಗದ ನಂತರ ನೀಡಲಾಗಿದೆ. ಅಗತ್ಯವಿರುವ ಕಡೆ ಇಂಗ್ಲಿಷ್ ಮೂಲ ಪದಗಳನ್ನು ಆವರಣದಲ್ಲಿ ನೀಡಲಾಗಿದೆ.\ndoctitle=History Chapter %d (Kannada)\n" % (num, kn, en, num))
if os.path.exists(bd + "/extras_tb.md"): pass
r = subprocess.run(["python", "-I", os.path.join(SP, "conv.py"), os.path.abspath(bd)], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=SP)
print(r.stdout.strip() or r.stderr[-300:])
print(ch, "entries", cnt, "dropped", len(drop), "missing", len(missing), missing[:5])
