import re,io,sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
src=io.open('parse_cseX.py',encoding='utf-8-sig').read()
src=src.split('# build records')[0]
exec(src)
for i,(cand,pos,aidx,qn) in enumerate(qlist):
    if qn in (22,23,25,47,49,50,52,80,82,85,159,161): print(i,qn,cand,pos,aidx, lines[cand][1][:50] if cand is not None else None)

