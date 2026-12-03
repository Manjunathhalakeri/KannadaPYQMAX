import re, parse_misc as P
t = P.clean(open('txt_k21.txt', encoding='utf-8').read())
t = re.sub(r'=====PAGE (\d+)=====\n', '\n', t)
parts = re.split(r'(?m)^Answer Sheet\s*$', t)
kre = re.compile(r'(?m)^(\d{1,4})\.\s*\n\(([A-E])\)\s*$')
tot = 0
print(len(parts), 'parts')
for i, p in enumerate(parts):
    if i == 0: continue
    ks = list(kre.finditer(p)); end = 0; n = 0
    for m in ks:
        if m.start() - end > 6: break
        end = m.end(); n += 1
    q = p[end:]
    bl = P.find_blocks(q, False)
    tot += n
    nums = [x[0] for x in bl]
    print(i, 'keys', n, 'Qs(next part)', len(bl), nums[:3], nums[-2:])
print(tot)
