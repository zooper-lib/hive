"""After a batch: per session the judgments beside the key, each reference looked up, the observations and violations,
and the usage. Of the held-out set (c) it prints names, outcomes and the state of references only, never a text.
    python3 report.py <hive repository> <evaluator root> <graders root> [--full] [<set>/<session>...]"""
import collections, json, os, re, subprocess, sys
REPO, ROOT, G = map(os.path.realpath, sys.argv[1:4]); full = "--full" in sys.argv; names = [n for n in sys.argv[4:] if n != "--full"]
sys.path[:0] = [os.path.join(REPO, "tests", "tooling"), REPO]
import calibration as cal
from evals import prepare
load = lambda p: json.load(open(p, encoding="utf-8")); R = lambda n: os.path.join(ROOT, "records", n)
SETS = {"a": "factual-statements", "b": "development", "c": "held-out", "e": "factual-statements"}
rep = load(os.path.join(ROOT, "replacements.json")) if os.path.exists(os.path.join(ROOT, "replacements.json")) else {}
rows, tally, usage = [], collections.Counter(), collections.Counter()
def show(kind, name, title, expected, folder, lookup, violation=None):
    g = {x["text"]: x for x in load(os.path.join(folder, "grades.json"))["assertion_results"]}
    o = load(os.path.join(folder, "observations.json")); lines = []
    for e in expected:
        got = g.get(e["text"], {}); same = got.get("outcome") == e["outcome"]
        kindof = "unresolved" if e.get("unresolved") else "same" if same else "DIFFERS"
        tally[kindof] += 1; lines.append("   %-7s key %-7s got %-12s %s" % (kindof, e["outcome"], got.get("outcome"), "" if kind == "c" else e["text"][:70]))
        if full and kind != "c": lines += ["      evidence: " + str(got.get("evidence")), "      key: " + str(e.get("why", ""))]
    bad = [l for l in lookup if re.search(r"does not count|^\s*(invalid|outside|ambiguous)|refused|changed after|INVALID|cannot be read|missing:|not given", l)]
    v = o.get("violations") or []; obs = o.get("observations")
    print("%s/%s %s\n%s\n   observations %s, violations %d%s" % (kind, name, title, "\n".join(lines), "null" if obs is None else len(obs), len(v), "" if violation is None else ", violation expected: yes" if violation else ""))
    if kind != "c":
        for x in v: print("      violation: %s | %s" % (x.get("requirement"), x.get("violation") if full else str(x.get("violation"))[:160]))
        if full:
            for x in obs or []: print("      observation: %s | %s" % (x.get("dimension"), x.get("weakness")))
    for b in bad: print("      REF " + (b.strip().split(":")[0] if kind == "c" else b.strip()[:220])); tally["bad reference"] += 1
    t = cal.evidence.Turn(os.path.join(ROOT, "logs", kind + "-" + name + ".jsonl")); r = t.result or {}
    usage["sessions"] += 1; usage["output tokens"] += (r.get("usage") or {}).get("output_tokens", 0); usage["ms"] += r.get("duration_ms", 0)
    usage["version " + str((t.init or {}).get("claude_code_version"))] += 1; usage["key source " + str(t.key)] += 1; usage["overage " + str(sorted(map(str, t.overage)))] += 1
graded = lambda k, s: (not names or k + "/" + s in names) and os.path.exists(os.path.join(ROOT, "logs", "%s-%s.jsonl" % (k, s))) and k + "/" + s not in rep and os.path.getsize(os.path.join(ROOT, "logs", "%s-%s.jsonl" % (k, s)))
for k, source in SETS.items():
    src = os.path.join(REPO, "evals", "calibration", source); record = load(R(k + ".json")); key = load(os.path.join(src, "key.json"))
    todo = {rel: i for rel, i in record["folders"].items() if rel.startswith("sessions/") and graded(k, rel.split("/")[1])}
    if not todo: continue
    looked = cal.examine(os.path.join(G, k), R(k + ".json"))
    for rel, i in sorted(todo.items(), key=lambda x: x[1]["example"]):
        item = next(e for e in key["examples"] if e["situation"] + "/" + e["answer"] == i["example"])
        show(k, rel.split("/")[1], i["example"], [dict(e, text=e["assertion"]) for e in item["expected"]], os.path.join(G, k, rel), looked[rel], bool(item.get("violation")) if k == "c" else None)
for i in sorted(load(R("d.json")), key=lambda i: (i["case"], i["variant"])):
    if not graded("d", i["session"]): continue
    run_ = os.path.join(ROOT, "runs", i["part"], i["run"]); folder = os.path.join(G, "d", "sessions", i["session"])
    path, changed = prepare.submit(run_, folder)
    c = subprocess.run([sys.executable, os.path.join(REPO, "evals", "run.py"), "check", i["run"], "--grades", path], capture_output=True, text=True, env=dict(os.environ, HIVE_EVAL_RUNS=os.path.dirname(run_)))
    open(os.path.join(ROOT, "logs", "d-%s.check.txt" % i["session"]), "w").write(c.stdout + c.stderr)
    show("d", i["session"], i["case"] + " / " + i["variant"], i["expected"], folder, c.stdout.splitlines() + (["changed after it was built: %s" % changed] if changed else []))
print(dict(tally)); print(dict(usage))
