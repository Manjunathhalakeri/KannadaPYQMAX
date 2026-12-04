import re, io, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = 0
for d in sys.argv[1:]:
    for f in glob.glob(d + '/out_C*_*.txt'):
        t = io.open(f, encoding='utf-8-sig').read()
        t2, k = re.subn(r'(?m)^(=== G\d{5} \|)[ \t]*$', r'\1 Model', t)
        if k:
            io.open(f, 'w', encoding='utf-8', newline='\n').write(t2); n += k
print('fixed', n)
