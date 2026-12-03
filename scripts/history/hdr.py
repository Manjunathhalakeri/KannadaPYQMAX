import re,sys
t=open(sys.argv[1],encoding='utf8').read()
L=t.split('\n')
# chapter headers: line that is integer followed by title then question 1.
for i,l in enumerate(L):
    if re.fullmatch(r'\d{1,2}',l.strip()) and i+3<len(L):
        nxt=' | '.join(x for x in L[i+1:i+5])
        if re.search(r'^\d+\. ',L[i+2]) or re.search(r'^\d+\. ',L[i+3]) or re.search(r'^\d+\. ',L[i+4]):
            print(i,l,nxt)
print([ (i,l) for i,l in enumerate(L) if re.search(r'Explanation|Exp\.|Solution',l)][:10])
