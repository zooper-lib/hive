"""Examine every log again. python3 examine.py <hive repository> <evaluator root> <graders root>. Procedure only."""
import glob, json, os, sys
REPO, E, G = map(os.path.realpath, sys.argv[1:4]); sys.path[:0] = [os.path.join(REPO, "tests", "tooling"), REPO]
import calibration as cal
bad = n = 0; order = []
for p in sorted(glob.glob(E + "/logs/*.jsonl")):
    name = os.path.basename(p)[:-6]
    if "probe" in name: continue
    k, s = name.split("-"); rec = E + "/records/%s.json" % k
    if k == "d":
        i = next(i for i in json.load(open(rec)) if i["session"] == s); rec = "%s/runs/%s/%s/prepared/%s.json" % (E, i["part"], i["run"], s)
    r = cal.session(p, os.path.join(G, k, "sessions", s), rec); init = cal.evidence.Turn(p).init; n += 1
    tools = sorted(init["tools"]) == ["Bash", "Edit", "Glob", "Grep", "Read", "Write"] and not init["mcp_servers"]
    if r.invalid or r.unclear or not tools or init.get("memory_paths") or init["model"] != "claude-opus-5-5": bad += 1; print(name, r.invalid, r.unclear, tools)
    order += [name + ": " + a for a in r.attempt if "first reading" in a and "written before" not in a]
print(n, "sessions,", bad, "with something to look at;", order)
