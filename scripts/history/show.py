import json,sys
R={json.loads(l)['ref']:json.loads(l) for l in open(r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\chap.jsonl',encoding='utf8')}
for k in sys.argv[1:]:
    print(json.dumps(R[k],ensure_ascii=False,indent=1))
