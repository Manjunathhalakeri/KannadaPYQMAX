import subprocess, os, sys
for n in range(1, 37):
    ch = "H%02d" % n
    if os.path.exists("ch%s_hc_raw3.pdf" % ch) and os.path.exists("ch%s_hc_meta.json" % ch): continue
    r = subprocess.run(["python", "build3hc.py", ch], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(ch, (r.stdout.strip().splitlines() or [r.stderr[-200:]])[-1], flush=True)
