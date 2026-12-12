# Phase 3: human spot-check. Random seed recorded for reproducibility.
import json, random
random.seed(20261212)
d = json.load(open("audit/extracted.json"))
sel = random.sample([x["paper_id"] for x in d], 5)
print("Selected:", sorted(sel))
for pid in sorted(sel):
    p = next(x for x in d if x["paper_id"]==pid)
    print(pid, p["arxiv_id"], "acc=",p["reported_accuracy"], "n=",p["reported_n"], "m=",p["reported_m"])
