import re
for k,pg in [("ssc",10),("rrb",20),("cseA",30),("cseM",30),("cseX",60),("chap",30),("y33a",60),("y33m",80)]:
    t=open("hist/txt_%s.txt"%k,encoding="utf-8").read()
    m=re.search(r"=====PAGE %d=====\n(.*?)(?======PAGE)"%pg,t,re.S)
    print("#######",k,"page",pg); print(m.group(1)[:1100].replace("\n\n","\n"))
