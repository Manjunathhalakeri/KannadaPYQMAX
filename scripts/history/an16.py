import re,io,sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
t=io.open('txt_cseX.txt',encoding='utf-8').read()
for n in (161,163,210,307,127):
    m=re.search(r'(?m)^\s*%d\.[^\n]*'%n,t)
    print(n,'->',t[m.start():m.start()+330].replace('\n',' | ')); print('==')
