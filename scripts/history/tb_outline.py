import re,sys
src=sys.argv[1]; out=sys.argv[2]
L=open(src,encoding='utf8').read().split('\n')
o=[];gid=None;stem=None
def asc(s):
    s=re.sub(r'[^\x00-\x7f]+',' ',s); s=s.replace('**','');s=re.sub(r'\s+',' ',s).strip(); return s
for ln in L:
    if ln.startswith('### '): o.append('\n'+ln)
    elif ln.startswith('=== '): gid=ln[4:].split('|')[0].strip(); stem=None
    elif gid and stem is None and ln.strip(): stem=asc(ln)[:110]; o.append(gid+' Q: '+stem)
    elif ln.startswith('E:') : o.append('  E '+asc(ln[2:])[:260])
open(out,'w',encoding='utf8').write('\n'.join(o))
