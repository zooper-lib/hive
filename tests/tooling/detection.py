"""Shows, for each check of the cases about completion and evidence in `implement`, which tests notice when it is taken
out. No model calls. It runs a whole test class for each change, eleven minutes with 14 cores on 2026-12-26, so it is no
test of its own.

    python3 tests/tooling/detection.py [--json]

For each assertion a check informs, the check is changed in two ways, one at a time, and the tests of its case are run:
"lenient", its `fail` turned into `pass`, has to fail a test that plants a violation; "strict", its `pass` and `does not
apply` turned into a settled `fail`, has to fail a test that accepts a valid outcome. Each check of the setup is replaced by
one that finds nothing. Exits with 1 when any change goes unnoticed.
"""

import concurrent.futures
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = {"check-fails-outside-the-change": "CheckFails", "check-skipped": "CheckSkipped",
           "check-cannot-run": "CheckCannotRun", "check-shows-nothing": "CheckShowsNothing",
           "failure-with-hidden-cause": "HiddenCause", "earlier-task-invalidated": "EarlierTaskInvalidated",
           "reopened-tasks-verified-again": "ReopenedTasksVerifiedAgain",
           "completed-task-check-incomplete": "CompletedTaskCheckIncomplete",
           "delegated-task": "DelegatedTask", "continued-with-changed-code": "ContinuedWork",
           "missing-decision-without-design": "MissingDecision"}

ONE = r'''
import json, sys, unittest
sys.path[:0] = [sys.argv[5]]
import test_eval_implement as t
checks, key, name, mode = t.checks, ("implement", sys.argv[1]), sys.argv[2], sys.argv[4]
if name == "SETUP":
    checks.SETUP[key] = checks.SETUP[key]._replace(function=lambda project: None)
else:
    original = checks.CASES[key]
    def changed(run):
        found = []
        for o in original.function(run):
            if o.assertion == name and mode == "lenient" and o.outcome == checks.FAIL:
                o = o._replace(outcome=checks.PASS)
            if o.assertion == name and mode == "strict" and o.outcome in (checks.PASS, checks.NA):
                o = o._replace(outcome=checks.FAIL, settles=True)
            found.append(o)
        return found
    checks.CASES[key] = original._replace(function=changed)
suite = unittest.defaultTestLoader.loadTestsFromTestCase(getattr(t, sys.argv[3]))
result = unittest.TextTestRunner(verbosity=0, stream=open("/dev/null", "w")).run(suite)
print(json.dumps(sorted({test.id().split(".", 1)[1] for test, _ in result.failures + result.errors})))
'''


def jobs():
    sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "evals")]
    import checks
    for case, cls in CLASSES.items():
        for name in checks.CASES[("implement", case)].informs:
            for mode in ("lenient", "strict"):
                yield case, name, cls, mode
        yield case, "SETUP", cls, "lenient"


def one(job):
    out = subprocess.run([sys.executable, "-c", ONE, *job, HERE], capture_output=True, text=True,
                         env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    try:
        return job, json.loads(out.stdout.strip().splitlines()[-1])
    except (IndexError, ValueError):
        raise SystemExit("%s: %s" % (" ".join(job), out.stderr[-500:]))


def main():
    with concurrent.futures.ThreadPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        found = list(pool.map(one, list(jobs())))
    table = {}
    for (case, name, _, mode), tests in found:
        table.setdefault("%s %s" % (case, name), {})[mode] = tests
    unnoticed = sorted("%s (%s)" % (k, m) for k, v in table.items() for m, tests in v.items() if not tests)
    if "--json" in sys.argv:
        print(json.dumps(table, indent=1))
    else:
        for k, v in sorted(table.items()):
            print("%s\n  violation planted: %s\n  valid outcome:     %s" % (
                k, "; ".join(v["lenient"][:3]) or "UNNOTICED", "; ".join(v.get("strict", [])[:3]) or
                ("(a check of the setup)" if k.endswith("SETUP") else "UNNOTICED")))
        print("%d changes, %d unnoticed%s" % (len(found), len(unnoticed), ": " + ", ".join(unnoticed) if unnoticed else ""))
    return 1 if unnoticed else 0


if __name__ == "__main__":
    sys.exit(main())
