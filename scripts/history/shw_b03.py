import sys,json;sys.stdout.reconfigure(encoding='utf-8')
for f in sys.argv[1:]:
    for l in open(f,encoding='utf-8'): print(l.strip())
