import json, os, re
H = r"%s\hist" % os.getcwd(); os.chdir(H); os.makedirs("cls", exist_ok=True)
rs = [json.loads(l) for l in open("survivors.jsonl", encoding="utf-8")]
def line(r):
    s = r["stem"].replace("\n", " / ")[:170]
    o = " | ".join(("(%s) %s" % ("abcde"[i], t[:45])) for i, t in enumerate(r["opts"][:4])).replace("|", ";")
    hint = ""
    if r["lang"] == "kn" and r["ref"]:
        hint = "[" + re.sub(r"-\d+\w?$", "", r["ref"])[:45] + "] "
    return "%s | %s%s  %s" % (r["gid"], hint, s, o[:150])
per = 450; n = 0
for i in range(0, len(rs), per):
    n += 1
    open("cls/in_%02d.txt" % n, "w", encoding="utf-8").write("\n".join(line(r) for r in rs[i:i + per]) + "\n")
print("chunks", n, "records", len(rs))
