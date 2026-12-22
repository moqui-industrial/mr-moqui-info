import json, sys, collections
for p in sys.argv[1:]:
    d = json.load(open(p))
    res = [r for run in d["runs"] for r in run["results"]]
    c = collections.Counter(r["ruleId"].split(".")[-1] for r in res)
    print("==", p.split("/")[-1], len(res))
    for k, v in c.most_common(): print(f"  {v:5} {k}")
