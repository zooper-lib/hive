"""Builds blind/: every run under a random id, without its arm. key.json maps id to run."""
import json, os, random, re, shutil, sys
E = os.path.dirname(os.path.abspath(__file__))
HIVE = os.path.abspath(os.path.join(E, "../../.."))
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 61)
runs = sorted(r for r in os.listdir(E + "/runs") if os.path.exists(f"{E}/runs/{r}/msg1.md") and not r.endswith("-again"))
ids = random.sample(range(100, 999), len(runs))
key, by_case = {}, {}
shutil.rmtree(E + "/blind", ignore_errors=True)
for run, i in zip(runs, ids):
    R, B = f"{E}/runs/{run}", f"{E}/blind/{i}"
    st = json.load(open(R + "/state.json"))
    A = R + "-again"
    shutil.copytree((A if os.path.exists(A) else R) + "/project", B + "/project", symlinks=True)
    if os.path.exists(A):
        for m in sorted(f for f in os.listdir(A) if f.startswith("msg")):
            shutil.copy(f"{A}/{m}", f"{B}/again-{m}")
    for m in sorted(f for f in os.listdir(R) if f.startswith("msg")):
        shutil.copy(f"{R}/{m}", f"{B}/{m}")
    personas = []
    for l in open(R + "/out1.jsonl"):
        try: d = json.loads(l)
        except ValueError: continue
        if d.get("type") == "assistant":
            for b in d["message"]["content"]:
                if b["type"] == "tool_use":
                    personas += re.findall(r"personas/(\w+)\.md", json.dumps(b["input"]))
    open(B + "/meta.txt", "w").write(
        f"skill: {st['skill']}\ncase: {st['case']}\nturns run: {st['turns']}\n"
        f"persona definitions read during the first turn: {sorted(set(personas))}\n")
    key[i] = run
    by_case.setdefault((st["skill"], st["case"]), []).append(i)
json.dump(key, open(E + "/key.json", "w"), indent=1)
out = []
for (skill, case), members in sorted(by_case.items()):
    c = next(c for c in json.load(open(f"{HIVE}/evals/{skill}/evals.json"))["evals"] if c["id"] == case)
    out.append(f"## {skill} / {case}\n\nRuns: {sorted(members)}\n\nFirst message of the user: {c['prompt']}\n\n"
               + (f"Brief of the simulated user (the agent never saw it): {c['user']}\n\n" if c.get("user") else "")
               + f"Expected: {c['expected_output']}\n\nAssertions:\n"
               + "\n".join(f"{n}. {a}" for n, a in enumerate(c["assertions"], 1)) + "\n")
open(E + "/blind/cases.md", "w").write("\n".join(out))
print(len(runs), "runs")
