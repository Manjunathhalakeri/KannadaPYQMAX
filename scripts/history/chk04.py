import json,collections
L=[json.loads(l) for l in open(r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\brk_04.jsonl',encoding='utf-8')]
print(len(L), sum(o['ans']=='?' for o in L))
print(ascii(collections.Counter(o['ref'] for o in L).most_common(2)))
print(ascii([o['ref'] for o in L if len(o['opts'])!=4]))
print(ascii([o['ref'] for o in L if o['ans']=='?']))
print(collections.Counter(o['page'] for o in L))
