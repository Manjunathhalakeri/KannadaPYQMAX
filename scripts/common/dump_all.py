import os, subprocess, glob, json
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
dirs = [("k%02d" % n, "ch%02d_k2" % n) for n in range(1, 27) if n not in (17,)]
dirs.insert(16, ("parts17mk", "ch17a_k2")); dirs.insert(17, ("k17b", "ch17b_k2"))
for d, name in dirs:
    names = {"parts17mk": ["17a"], "k17b": ["17b"], "k15": ["15a", "15b"]}.get(d, [d[1:]])
    spec = [open(os.path.join("dedup", "dd_%s.txt" % nm), encoding="utf-8-sig").read().strip() for nm in names if os.path.exists(os.path.join("dedup", "dd_%s.txt" % nm))]
    open(name + "_dd.txt", "w", encoding="utf-8").write("\n".join(spec) + "\n")
    env = dict(os.environ, DEDUP=os.path.abspath(name + "_dd.txt"), DUMPMN=os.path.abspath("mnem/in_%s.txt" % name), DUMPJSON=os.path.abspath(name + "_meta.json"))
    r = subprocess.run(["python", "build_book_mk3.py", d, "tmp_dump.html"], env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(name, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:])
