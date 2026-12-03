import re, glob, collections
c = collections.Counter(); segs = []
for f in sorted(glob.glob("parts17mk/tipskn_*.txt")):
    for ln in open(f, encoding="utf-8-sig").read().splitlines():
        for part in ln.split("||"):
            if "**Elimination:**" in part:
                seg = part.split("**Elimination:**", 1)[1]
                segs.append(seg)
                for w in re.findall(r"[ಀ-೿‌]+", seg):
                    if re.search(r"(ಹೊರ|ತೆಗೆ|ನಿವಾರ|ಕೈಬಿಡ|ತಳ್ಳಿ|ಅಳಿಸ|ಬಿದ್ದು|ಬೀಳು|ಉಳಿ|ರದ್ದ|ತಪ್ಪಿಸ|ಹೊರಗ|ಕಳೆ|ವಜಾ|ಹೋಗು)", w): c[w] += 1
out = [f"segments {len(segs)}"] + [f"{w} {n}" for w, n in c.most_common(80)]
open("elim_words_out.txt", "w", encoding="utf-8").write("\n".join(out) + "\n\n" + "\n".join(segs[:12]))
print("ok")
