import sys, os, subprocess
# usage: build3ec.py Gxx  -> chExx_ec_raw3.pdf and chExx_ec_meta.json  (Economy chapter, answer + explanation directly below each question)
ch = sys.argv[1]
sp = os.path.dirname(os.path.abspath(__file__)); os.chdir(sp)
import pymupdf
def run(*a, **k): return subprocess.run(list(a), capture_output=True, text=True, encoding="utf-8", errors="replace", **k)
d = os.path.join("pol", "book_en", ch); name = "chP%s_pe" % ch[1:]
os.environ["DEDUP"] = os.path.abspath(os.path.join(d, "dd.txt"))
os.environ["MNEM"] = ""
os.environ["INLINE"] = "1"
os.environ["DUMPJSON"] = os.path.abspath(name + "_meta.json")
r = run("python", "build_book_en.py", d, name + "_3.html")
print(r.stdout.strip().replace("\n", " | ") if r.stdout.strip() else r.stderr[-600:])
hp = os.path.join(sp, name + "_3.html"); out = os.path.join(sp, name + "_3.pdf")
if os.path.exists(out): os.remove(out)
if os.environ.get("NOPRINT") == "1": raise SystemExit(0)
import tempfile, time
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
for tries in range(3):
    subprocess.run(["taskkill", "/F", "/IM", "chrome.exe"], capture_output=True)
    time.sleep(1)
    ud = os.path.join(tempfile.gettempdir(), "udp_t2")
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-first-run", "--disable-extensions", "--user-data-dir=" + ud,
           "--no-pdf-header-footer", "--print-to-pdf=" + out, "file:///" + hp.replace("\\", "/")]
    pr = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    t0 = time.time()
    while not os.path.exists(out) and time.time() - t0 < 240: time.sleep(1)
    time.sleep(2)
    try: pr.kill()
    except Exception: pass
    if os.path.exists(out): break
if not os.path.exists(out): raise SystemExit("PRINT FAILED " + ch)
m = pymupdf.open(out); m.save(name + "_raw3.pdf"); print("saved", name + "_raw3.pdf", len(m), "pages")




