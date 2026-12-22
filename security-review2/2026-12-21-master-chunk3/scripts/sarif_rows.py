import json, sys, re
p, rule = sys.argv[1], sys.argv[2]
d = json.load(open(p))
for run in d["runs"]:
    for r in run["results"]:
        if not r["ruleId"].endswith("." + rule): continue
        loc = r["locations"][0]["physicalLocation"]
        f = loc["artifactLocation"]["uri"]; l = loc["region"]["startLine"]
        test = "test" if re.search(r"(/tests?/|_tests?\.rs$|/tests\.rs$|testing|test_|/benches/)", f) else "src"
        print(test, f"{f}:{l}", loc["region"].get("snippet", {}).get("text", "").strip()[:110])
