import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
r=[json.loads(l) for l in open("raw/ssc.jsonl",encoding="utf-8")]
for x in r:
    if x["stem"][-1] not in "?.:_)\"": print(x["ref"],x["page"],repr(x["stem"][-160:]),x["opts"][:2])
