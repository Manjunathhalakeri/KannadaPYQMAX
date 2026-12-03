import os, glob, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# merge+mkau for chapters whose st chunks are all done, then print the next authoring job(s)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
for k in range(1, 17):
    c = 'S%02d' % k
    ins = glob.glob('st/in_%s_??.txt' % c); outs = glob.glob('st/out_%s_??.txt' % c)
    if ins and len(ins) == len(outs) and not os.path.exists('au/topics_%s.json' % c):
        r = subprocess.run(['python', 'merge_st.py', c], capture_output=True, text=True, encoding='utf-8'); print(r.stdout.strip()[-120:])
        r = subprocess.run(['python', 'mkau.py', c], capture_output=True, text=True, encoding='utf-8'); print(r.stdout.strip()[:60], r.stderr.strip()[-200:])
r = subprocess.run(['python', 'next_au.py', str(n)], capture_output=True, text=True, encoding='utf-8'); print(r.stdout.strip())
