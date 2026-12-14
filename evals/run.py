"""Runs an evaluation case with headless Claude Code and reports what it cost.

    python3 evals/run.py setup  <run> <skill> <case> [--plugin <dir>]
    python3 evals/run.py turn   <run> [<message>] [--absent] [--model <id>] [--effort <level>]
    python3 evals/run.py report <run>... [--messages]

A run lives in $HIVE_EVAL_RUNS/<run>/, outside this repository: `project/` (built from the case's
`files`, one dated commit per entry, then `uncommitted_files`), `hive/` (a copy of the plugin),
`out<n>.jsonl` and `msg<n>.md` for turn n. The first turn sends "/hive:<skill> <prompt>" unless a
message is given. A case's `preparation` is printed by `setup` and done by hand before the first turn.

Billing: the run uses the login of the Claude Code configuration it is started from. Every
ANTHROPIC_* variable is removed, so no API key is used. `report` shows `key` (must be "none") and
`overage` (must not contain True) for each turn. README.md says how a case is graded.
"""

import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import uuid

EVALS = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.join(os.path.dirname(EVALS), "plugin")
PRESENT = ("The user is present. Whenever the activity calls for the user, end your turn with your "
           "message to them; they answer in the next turn.")
ABSENT = ("The user cannot answer further questions in this session. Do what can properly be done "
          "without them, leave the files in the state they should be in at that point, and end with "
          "the message you would send to the user.")


def run_dir(name):
    base = os.environ.get("HIVE_EVAL_RUNS")
    if not base:
        sys.exit("Set HIVE_EVAL_RUNS to a directory outside this repository.")
    return os.path.join(base, name)


def case_of(skill, case):
    with open(os.path.join(EVALS, skill, "evals.json"), encoding="utf-8") as f:
        for entry in json.load(f)["evals"]:
            if entry["id"] == case:
                return entry
    sys.exit("No case '%s' in evals/%s/evals.json" % (case, skill))


def copy_into(source, project):
    if source.endswith("/"):
        subprocess.run(["cp", "-R", source + ".", project], check=True)
    else:
        shutil.copy(source, project)


def setup(args):
    entry, root = case_of(args.skill, args.case), run_dir(args.run)
    project = os.path.join(root, "project")
    os.makedirs(project)
    shutil.copytree(args.plugin or PLUGIN, os.path.join(root, "hive"))
    git = dict(os.environ, GIT_AUTHOR_NAME="dev", GIT_AUTHOR_EMAIL="dev@example.com",
               GIT_COMMITTER_NAME="dev", GIT_COMMITTER_EMAIL="dev@example.com")
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    for number, source in enumerate(entry.get("files", []), 1):
        copy_into(os.path.join(EVALS, args.skill, source), project)
        date = "2026-12-%02dT10:00" % number
        subprocess.run(["git", "add", "-A"], cwd=project, check=True)
        subprocess.run(["git", "commit", "-qm", "Step %d" % number, "--allow-empty"], cwd=project, check=True,
                       env=dict(git, GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date))
    for source in entry.get("uncommitted_files", []):
        copy_into(os.path.join(EVALS, args.skill, source), project)
    with open(os.path.join(root, "state.json"), "w") as f:
        json.dump({"session": str(uuid.uuid4()), "turns": 0, "skill": args.skill, "case": args.case,
                   "prompt": entry["prompt"], "multi_turn": "user" in entry}, f)
    if entry.get("preparation"):
        print("Preparation, by hand, before the first turn:\n" + entry["preparation"])


def turn(args):
    root = run_dir(args.run)
    with open(os.path.join(root, "state.json")) as f:
        state = json.load(f)
    number = state["turns"] + 1
    message = args.message or "/hive:%s %s" % (state["skill"], state["prompt"])
    absent = args.absent or (not state["multi_turn"] and not args.present)
    hive = os.path.join(root, "hive")
    command = ["claude", "-p", message,
               *(["--resume", state["session"]] if state["turns"] else ["--session-id", state["session"]]),
               "--model", args.model, "--effort", args.effort,
               "--plugin-dir", hive, "--add-dir", hive, "--setting-sources", "project", "--strict-mcp-config",
               "--permission-mode", "acceptEdits", "--allowedTools", "Bash Read Edit Write Grep Glob",
               "--disallowedTools", "WebSearch WebFetch AskUserQuestion Agent",
               "--append-system-prompt", ABSENT if absent else PRESENT,
               "--output-format", "stream-json", "--verbose"]
    config = os.environ.get("CLAUDE_CONFIG_DIR")
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC"))}
    if config:
        env["CLAUDE_CONFIG_DIR"] = config
    out = os.path.join(root, "out%d.jsonl" % number)
    with open(out, "w") as f:
        subprocess.run(command, cwd=os.path.join(root, "project"), env=env, stdin=subprocess.DEVNULL,
                       stdout=f, stderr=subprocess.STDOUT)
    state["turns"] = number
    with open(os.path.join(root, "state.json"), "w") as f:
        json.dump(state, f)
    with open(os.path.join(root, "msg%d.md" % number), "w") as f:
        f.write((records(out)["result"] or {}).get("result") or "NO RESULT")


def records(path):
    found = {"key": None, "overage": set(), "context": [], "reads": [], "tools": 0, "result": None}
    with open(path) as f:
        for line in f:
            try:
                record = json.loads(line)
            except ValueError:
                continue
            kind = record.get("type")
            if kind == "system" and record.get("subtype") == "init":
                found["key"] = record.get("apiKeySource")
            elif kind == "rate_limit_event":
                found["overage"].add(record["rate_limit_info"].get("isUsingOverage"))
            elif kind == "assistant" and not record.get("parent_tool_use_id"):
                usage = record["message"]["usage"]
                found["context"].append(usage["input_tokens"] + usage.get("cache_creation_input_tokens", 0)
                                        + usage.get("cache_read_input_tokens", 0))
                for block in record["message"]["content"]:
                    if block["type"] == "tool_use":
                        found["tools"] += 1
                        found["reads"] += re.findall(r"(?:hive/|\$\w+/|\}/)((?:docs|skills)/[\w./-]+\.md)", json.dumps(block["input"]))
            elif kind == "result":
                found["result"] = record
    return found


def report(args):
    for name in args.runs:
        root = run_dir(name)
        for out in sorted(glob.glob(os.path.join(root, "out*.jsonl"))):
            r = records(out)
            result = r["result"] or {}
            read = sorted(set(r["reads"]))
            size = sum(os.path.getsize(os.path.join(root, "hive", p)) for p in read
                       if os.path.exists(os.path.join(root, "hive", p)))
            print("%s %s key=%s overage=%s first_request=%s context_end=%s output=%s tool_calls=%d "
                  "hive_files_read=%d (%d bytes) seconds=%s" % (
                      name, os.path.basename(out)[:-6], r["key"], sorted(map(str, r["overage"])),
                      r["context"][0] if r["context"] else None, r["context"][-1] if r["context"] else None,
                      (result.get("usage") or {}).get("output_tokens"), r["tools"], len(read), size,
                      round(result.get("duration_ms", 0) / 1000)))
            if args.messages:
                print("    read: " + ", ".join(read))
                print(result.get("result") or "NO RESULT", "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("setup")
    p.add_argument("run"), p.add_argument("skill"), p.add_argument("case"), p.add_argument("--plugin")
    p.set_defaults(call=setup)
    p = sub.add_parser("turn")
    p.add_argument("run"), p.add_argument("message", nargs="?")
    p.add_argument("--absent", action="store_true"), p.add_argument("--present", action="store_true")
    p.add_argument("--model", default="claude-opus-5-5"), p.add_argument("--effort", default="high")
    p.set_defaults(call=turn)
    p = sub.add_parser("report")
    p.add_argument("runs", nargs="+"), p.add_argument("--messages", action="store_true")
    p.set_defaults(call=report)
    args = parser.parse_args()
    args.call(args)


if __name__ == "__main__":
    main()
