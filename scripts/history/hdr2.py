import re,sys
t=open(sys.argv[1],encoding='utf8').read()
L=t.split('\n')
for i,l in enumerate(L):
    if re.match(r'^1\. [A-Z]',l) and not re.match(r'^1\. \(',l):
        print(i,' || '.join(L[max(0,i-4):i+1]))
