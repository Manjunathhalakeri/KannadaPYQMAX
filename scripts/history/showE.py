import sys
sys.stdout.reconfigure(encoding='utf-8'); src=sys.argv[1]; ids=set(sys.argv[2].split(','))
L=open(src,encoding='utf-8').read().split('\n'); g=None
for ln in L:
    if ln.startswith('=== '): g=ln[4:].split('|')[0].strip()
    elif g in ids and ln.startswith('E:'): print(g, ln[2:].strip()[:900]); print()

