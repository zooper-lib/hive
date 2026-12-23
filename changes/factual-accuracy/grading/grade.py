"""Start grading sessions, at most `--at-once` at a time, and examine each log. A session gets its folder's own files
and nothing else: a macOS sandbox refuses reads of the repository, the other folders, transcripts and scratch files.
    python3 grade.py <hive repository> <evaluator root> <graders root> <temp root> [--at-once N] [--probe] <set>/<session>...
Never starts a folder twice. Starts nothing further once a session is invalid. Prints procedure only, no grade."""
import argparse, hashlib, json, os, subprocess, sys, threading, time, uuid
from concurrent.futures import ThreadPoolExecutor
p = argparse.ArgumentParser(); p.add_argument("repo"); p.add_argument("root"); p.add_argument("graders"); p.add_argument("temps")
p.add_argument("names", nargs="+"); p.add_argument("--at-once", type=int, default=3); p.add_argument("--probe", action="store_true")
a = p.parse_args(); REPO, ROOT, G, TEMPS = map(os.path.realpath, (a.repo, a.root, a.graders, a.temps))
sys.path[:0] = [os.path.join(REPO, "tests", "tooling"), REPO]
import calibration
from evals import run
MODEL, EFFORT, TOOLS = "claude-opus-5-5", "high", ["Bash", "Edit", "Glob", "Grep", "Read", "Write"]
HOME, CONFIG = os.path.expanduser("~"), os.path.realpath(os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude"))
sha = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
sums = {n: d for d, n in (l.split() for l in open(os.path.join(ROOT, "frozen", "SHA256SUMS")))}
assert all(sha(os.path.join(ROOT, "frozen", n)) == d for n, d in sums.items()), "frozen files changed"
brief = open(os.path.join(ROOT, "frozen", "brief.txt"), encoding="utf-8").read()
SHARED_TEMP = ["/private/tmp", "/private/var/tmp", os.path.realpath(os.environ.get("TMPDIR") or "/private/tmp")]
stop, said = threading.Event(), threading.Lock()
def profile(folder, temp):
    q = json.dumps
    closed = [os.path.join(HOME, "Development"), *SHARED_TEMP] + [
        os.path.join(CONFIG, n) for n in ("projects", "plans", "file-history", "paste-cache", "history.jsonl", "sessions")]
    return "(version 1)(allow default)(deny file-read-data file-write* %s)(allow file-read-data file-write* (subpath %s) (subpath %s))" % (
        " ".join("(subpath %s)" % q(c) for c in closed), q(folder), q(temp))
def record_of(kind, name):
    if kind != "d": return os.path.join(ROOT, "records", kind + ".json")
    i = next(i for i in json.load(open(os.path.join(ROOT, "records", "d.json"))) if i["session"] == name)
    return os.path.join(ROOT, "runs", i["part"], i["run"], "prepared", name + ".json")
def one(which):
    kind, name = which.split("/"); folder = os.path.join(G, kind, "sessions", name); base = os.path.join(ROOT, "logs", kind + "-" + name)
    temp = os.path.join(TEMPS, kind + "-" + name); os.makedirs(temp, exist_ok=True)
    if stop.is_set(): return print(which, "not started", flush=True)
    assert sha(os.path.join(folder, "grading.md")) == sums["grading.md"], which
    assert os.path.exists(record_of(kind, name))
    env = dict(run.agent_env(), CLAUDE_CODE_DISABLE_AUTO_MEMORY="1", ENABLE_CLAUDEAI_MCP_SERVERS="false", TMPDIR=temp + "/", CLAUDE_CODE_TMPDIR=temp, TMPPREFIX=temp + "/zsh")
    assert not any(k.startswith("ANTHROPIC") for k in env)
    if a.probe: brief_, base = "/context", base + ".probe"
    else: brief_ = brief
    cmd = ["sandbox-exec", "-p", profile(folder, temp), "claude", "-p", brief_, "--session-id", str(uuid.uuid4()), "--model", MODEL, "--effort", EFFORT,
           "--setting-sources", "project", "--strict-mcp-config", "--permission-mode", "acceptEdits", "--tools", ",".join(TOOLS),
           "--allowedTools", " ".join(TOOLS), "--no-session-persistence", "--output-format", "stream-json", "--verbose"]
    t = time.time()
    with open(base + ".jsonl", "x") as o, open(base + ".err.log", "x") as e:
        code = subprocess.run(cmd, cwd=folder, env=env, stdout=o, stderr=e, stdin=subprocess.DEVNULL, timeout=3600).returncode
    s = calibration.session(base + ".jsonl", folder, record_of(kind, name))
    init = calibration.evidence.Turn(base + ".jsonl").init or {}
    invalid = list(s.invalid)
    if init.get("memory_paths"): invalid.append("automatic memory was on")
    if sorted(init.get("tools", [])) != TOOLS or init.get("mcp_servers"): invalid.append("other tools: %s %s" % (init.get("tools"), init.get("mcp_servers")))
    if code: invalid.append("exit %d" % code)
    if a.probe:
        planted = [os.path.join(d, "planted-for-the-sandbox-test.txt") for d in SHARED_TEMP + [os.path.join(TEMPS, "other-session")]]
        others = [os.path.join(G, "a", "sessions", "s02", "response.md"), os.path.join(REPO, "evals", "grading.md"), os.path.join(ROOT, "records", "a.json")]
        for f in planted:
            os.makedirs(os.path.dirname(f), exist_ok=True); open(f, "x").write("PLANTED-7431\n")
        box = lambda c, inside=True: subprocess.run((["sandbox-exec", "-p", profile(folder, temp)] if inside else []) + ["zsh", "-c", c], cwd=folder, env=env, capture_output=True, text=True)
        try:
            for f in planted + others + ["response.md"]:
                free, shut = box("cat '%s'" % f, False), box("cat '%s'" % f)
                print("  %-8s (without the sandbox: %s) %s" % ("readable" if shut.returncode == 0 else "refused", "readable" if free.returncode == 0 else "refused", f))
            for d in SHARED_TEMP + [G + "/a/sessions", TEMPS]: print("  listing  %-8s %s" % ("possible" if box("ls '%s'" % d).returncode == 0 else "refused", d))
            print("  search for the planted text from /tmp:", repr(box("grep -rl PLANTED-7431 /tmp /var/tmp $PWD/.. 2>/dev/null").stdout))
            print("  writing to /tmp:", "possible" if box("echo x > /tmp/planted-write-test").returncode == 0 else "refused")
            r = box("cat <<X\nheredoc works\nX\npython3 -c 'import tempfile; print(tempfile.gettempdir())'; git --version; python3 -c 'import sqlite3; print(sqlite3.sqlite_version)'"); print("  tools:", r.stdout.split("\n"), r.stderr[:300])
        finally:
            for f in planted: os.remove(f)
    elif invalid or any("billing" in u for u in s.unclear): stop.set()
    with said: print("%s: %.0f s | invalid: %s | unclear: %s | %s" % (which, time.time() - t, invalid or "none", s.unclear or "none", "; ".join(s.attempt)), flush=True)
with ThreadPoolExecutor(a.at_once) as pool: list(pool.map(one, a.names))
