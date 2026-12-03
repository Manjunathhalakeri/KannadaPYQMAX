import sys
p=sys.argv[1]
s=open(p+r'\w_brk03\p066.jsonl',encoding='utf-8').read()
for a,b in [('ಪರಿಪೂರ್ಣ','ಭರಪೂರ್ಣ'),('ಸ್ವಾಯಂತ್ರ್ಯ','ಸ್ವನಿಯಂತ್ರಣ'),('ಸಂತ ನಿಂಬಾರ್ಕ ಅಕ್ಬರನ ಸಮಕಾಲೀನನಾಗಿದ್ದ,','ಸಂತ ನಿಂಬಾರ್ಕಾ ಅಕ್ಬರನ ಸಮಕಾಲೀನನಾಗಿದ್ದ.'),('ಸರ್ಹಿಂದಿಯಿಂದ','ಸಿರ್ಹಿಂದಿಯಿಂದ'),('ಹೊಗಳುವವನು','ಕೊಂಡಾಡುವವನು'),('ದೂಷಿಸುವವನು, ಆತನು','ದೂಷಿಸುವವನು, ಅವನು')]:
    assert a in s,a; s=s.replace(a,b)
open(p+r'\w_brk03\p066.jsonl','w',encoding='utf-8').write(s)
t=open(p+r'\w_brk03\p061.jsonl',encoding='utf-8').read()
assert 'ಪರಿಪೂರ್ಣ' in t; open(p+r'\w_brk03\p061.jsonl','w',encoding='utf-8').write(t.replace('ಪರಿಪೂರ್ಣ','ಭರಪೂರ್ಣ'))
