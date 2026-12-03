import sys
src, dst = sys.argv[1], sys.argv[2]
with open(src, encoding='utf-8') as f:
    t = f.read()
with open(dst, 'a', encoding='utf-8') as f:
    f.write(t)
print('appended', t.count('=== '))
