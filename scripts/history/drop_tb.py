import sys,re
d=sys.argv[1]; p=f'{d}/extras_tb.md'
t=open(p,encoding='utf-8').read()
bl=re.split(r'(?=^## after=)',t,flags=re.M)
bl=[b for b in bl if not (b.startswith('## after=H06726') or b.startswith('## after=H02749'))]
open(p,'w',encoding='utf-8').write(''.join(bl))
