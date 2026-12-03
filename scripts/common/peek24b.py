import re, glob
for f in sorted(glob.glob('parts24/src_*.txt')):
    for m in re.finditer(r'(?ms)^=== (\S+) \| (.*?)\n(.*?)(?=^===|^#|\Z)', open(f, encoding='utf-8-sig').read()):
        l = m.group(3).split('\n')
        print(m.group(1), l[0][:95])
