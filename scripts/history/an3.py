import re,io,sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
t=io.open('txt_cseX.txt',encoding='utf-8').read()
for n in (24,48,51,81,160,423):
    for m in re.finditer(r'(?m)^\s*%d\.[^\n]*'%n,t):
        print(n,'->',t[m.start():m.start()+700].replace('\n',' | ')); print('----')
