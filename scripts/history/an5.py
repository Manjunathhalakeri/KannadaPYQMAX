import re,io,sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
src=io.open('parse_cseX.py',encoding='utf-8-sig').read().split('# build records')[0]
exec(src)
for i in list(range(946,1012)): print(i,lines[i][0],lines[i][1][:110])
