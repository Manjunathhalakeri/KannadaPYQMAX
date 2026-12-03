import io, re, sys
h = io.open(sys.argv[1], encoding='utf-8').read()
print(len(h), 'qb', h.count('class="qb"'), 'ab', h.count('class="ab"'), 'h2', h.count('<h2'), 'table', h.count('<table'))
parts = re.split(r'(?=<div class="qb")', h)
L = sorted(((len(p), p[:100]) for p in parts), reverse=True)[:5]
for n, p in L: print(n, ascii(p)[:160])
