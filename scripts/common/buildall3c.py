import sys, os, subprocess, time
# usage: buildall3.py ch01,ch02,...   builds each chapter sequentially with build3c.py, logs to buildall3c_log.txt
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
D = {"ch%02d" % n: ("k%02d" % n, "ch%02d_k2" % n) for n in range(1, 27)}
D["ch17a"] = ("parts17mk", "ch17a_k2"); D["ch17b"] = ("k17b", "ch17b_k2")
log = open("buildall3c_log.txt", "a", encoding="utf-8")
for c in sys.argv[1].split(","):
    d, name = D[c]; t = time.time()
    env = dict(os.environ, LIMIT=os.environ.get("LIMIT", "1700000"))
    r = subprocess.run(["python", "build3c.py", d, name], capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    msg = "%s %s %.0fs | %s" % (time.strftime("%H:%M:%S"), name, time.time() - t, (r.stdout.strip().splitlines() or [""])[-1] + (" ERR " + r.stderr[-200:] if r.returncode else ""))
    print(msg); log.write(msg + "\n"); log.flush()
log.write("ALLDONE\n"); log.flush()


