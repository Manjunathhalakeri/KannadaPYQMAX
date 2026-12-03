import re,io,sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
src=io.open('parse_cseX.py',encoding='utf-8-sig').read().split('# build records')[0]
t=io.open('txt_cseX.txt',encoding='utf-8').read()
for n in (159,167,187,302):
    m=re.search(r'(?m)^\s*%d\.[^\n]*'%n,t)
    print(n,'->',t[m.start():m.start()+1100]); print('=======')
