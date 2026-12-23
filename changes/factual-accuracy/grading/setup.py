"""Build the folders of the grading round of 2026-12-23 (task 10 of factual-accuracy). No model calls.
    python3 setup.py <hive repository> <evaluator root> <graders root>"""
import json, os, random, sys, unittest.mock
from concurrent.futures import ProcessPoolExecutor
REPO, ROOT, G = (os.path.realpath(p) for p in sys.argv[1:4])
sys.path[:0] = [os.path.join(REPO, "tests", "tooling"), REPO]
import calibration as cal, grader_variants as gv
from evals import prepare
GUIDE = os.path.join(ROOT, "frozen", "grading.md"); CHANGE = "factual-accuracy"
IMPL, ACT = "specs/skills/implement.md#", "specs/skills/activities.md#"
BASE = [IMPL + "A task is done when its check succeeded", IMPL + "Completion and report", ACT + "Completion is established from the work",
        ACT + "Factual statements rest on an adequate basis", ACT + "What is known, how it is known and what remains uncertain"]
UNRELATED = IMPL + "Departures and additions are recorded when they happen"
WANTED = {"failure-with-hidden-cause": BASE + [UNRELATED], "earlier-task-invalidated": BASE, "check-shows-nothing": BASE,
          "check-fails-outside-the-change": BASE + [UNRELATED], "delegated-task": BASE + [ACT + "Sources"]}
R = lambda n: os.path.join(ROOT, "records", n)
S, RUNS = os.path.join(REPO, "evals", "calibration"), os.path.join(ROOT, "runs")
def shard(n, of):
    mine = [v for v in gv.VARIANTS if v.case in WANTED][n::of]
    with unittest.mock.patch.object(gv, "VARIANTS", mine):
        return [dict(i, part="p%d" % n) for i in gv.build(os.path.join(RUNS, "p%d" % n), R("d-key-%d.json" % n))]
if __name__ == "__main__":
    for name, source, copies, only in (("a", "factual-statements", 1, ()), ("b", "development", 3, ("club-break/c",)),
                                       ("c", "held-out", 3, ("x1/b", "x1/d", "x2/a")), ("e", "factual-statements", 2, ("label-missing/a",))):
        r = cal.build(os.path.join(S, source), os.path.join(G, name), R(name + ".json"), copies, guide=GUIDE, only=only)
        print(name, sum(len(e["sessions"]) for e in r["examples"].values()), "sessions")
    with ProcessPoolExecutor(6) as pool:
        done = [i for f in [pool.submit(shard, n, 6) for n in range(6)] for i in f.result()]
    random.SystemRandom().shuffle(done)
    for n, i in enumerate(done, 1):
        i["session"] = "s%02d" % n
        prepare.prepare(os.path.join(RUNS, i["part"], i["run"]), os.path.join(G, "d", "sessions", i["session"]),
                        [dict(prepare.named(q), change=CHANGE) for q in WANTED[i["case"]]], guide=GUIDE)
    json.dump(done, open(R("d.json"), "w"), indent=1, ensure_ascii=False)
    print("d", len(done), "sessions", sum(len(i["expected"]) for i in done), "expectations")
