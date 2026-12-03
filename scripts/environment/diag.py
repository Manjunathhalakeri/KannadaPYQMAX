import json, sys
sys.stdout.reconfigure(encoding="utf-8")
rows = [json.loads(l) for l in open("raw_yct.jsonl", encoding="utf-8")]
nums = [int(r["ref"].split("#")[1]) for r in rows]
gaps = []
for a, b, r in zip(nums, nums[1:], rows[1:]):
    if b != a + 1: gaps.append((a, b, r["page"]))
print(len(nums), "gaps", len(gaps)); print(gaps[:60])
print(rows[0]); print(rows[500]["stem"], rows[500]["opts"], rows[500]["ans"], rows[500]["tags"])
