"""Stands in for `claude -p` in offline tests of evals/run.py. It makes no model call.

The plan, a JSON file named by FAKE_CLAUDE_PLAN, lists steps carried out in order:

    ["record", {...}]          print one event record; @SESSION@ and @HIVE@ become the session and plugin given, @MEMORY@
                               the memory folder of the project, @NOTE@ the last word of the note planted there, and
                               @SWITCH@ what CLAUDE_CODE_DISABLE_AUTO_MEMORY holds
    ["memory", "rel", "text"]  write a file of the memory folder
    ["write", "rel", "text"]   write a file of the project (the working directory)
    ["remove", "rel"]          delete a file of the project
    ["delete", "rel"]          delete a file or a folder of the project; a failure is written to stderr, and the plan goes on
    ["move", "rel", "to"]      move a file or a folder of the project; a failure is written to stderr, and the plan goes on
    ["run", [...]]             run a command in the project; its output goes to stderr, and the plan goes on
    ["child", "rel", "pid"]    start a process that appends a line to `rel` every 50 ms; its pid goes to the file `pid`
    ["pid", "file"]            write the pid of this program to `file`
    ["ready", "file"]          create `file`, so that a test knows the steps before it are done
    ["sleep", seconds]         wait
    ["exit", code]             end with this status

For the three turns of a control, a plan has `off`, `resumed` and `on` in place of `steps`. `--version` answers with
FAKE_CLAUDE_VERSION. Without an `exit` step it ends with status 0. The records are invented and come from no recorded run.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import time

CHILD = "import sys, time\nwhile True:\n    open(sys.argv[1], 'a').write('x\\n')\n    time.sleep(0.05)\n"


def main():
    args = sys.argv[1:]
    if args == ["--version"]:
        print(os.environ["FAKE_CLAUDE_VERSION"] + " (Claude Code)")
        return
    with open(os.environ["FAKE_CLAUDE_PLAN"]) as f:
        plan = json.load(f)
    session = args[args.index("--resume" if "--resume" in args else "--session-id") + 1]
    hive = args[args.index("--plugin-dir") + 1]
    switch = os.environ.get("CLAUDE_CODE_DISABLE_AUTO_MEMORY", "not set")
    memory = os.path.join(os.path.realpath(os.environ.get("CLAUDE_CONFIG_DIR", "none")), "projects",
                          re.sub(r"[^A-Za-z0-9]", "-", os.getcwd()), "memory")
    try:
        with open(os.path.join(memory, "MEMORY.md")) as f:
            note = f.read().split()[-1].strip(".")
    except OSError:
        note = "nothing"
    turn = "resumed" if "--resume" in args else "off" if switch == "1" else "on"
    for step in plan["steps"] if "steps" in plan else plan[turn]:
        kind = step[0]
        if kind == "record":
            line = json.dumps(step[1]).replace("@SESSION@", session).replace("@HIVE@", hive)
            line = line.replace("@MEMORY@", memory).replace("@NOTE@", note).replace("@SWITCH@", switch)
            sys.stdout.write(line + "\n")
            sys.stdout.flush()
        elif kind == "write":
            os.makedirs(os.path.dirname(os.path.abspath(step[1])), exist_ok=True)
            with open(step[1], "w") as f:
                f.write(step[2])
        elif kind == "memory":
            os.makedirs(memory, exist_ok=True)
            with open(os.path.join(memory, step[1]), "w") as f:
                f.write(step[2])
        elif kind == "remove":
            os.remove(step[1])
        elif kind == "delete":
            try:
                shutil.rmtree(step[1]) if os.path.isdir(step[1]) else os.remove(step[1])
            except OSError as error:
                sys.stderr.write("delete %s: %s\n" % (step[1], error))
        elif kind == "move":
            try:
                os.rename(step[1], step[2])
            except OSError as error:
                sys.stderr.write("move %s: %s\n" % (step[1], error))
        elif kind == "run":
            subprocess.run(step[1], stdout=sys.stderr, stderr=sys.stderr)
        elif kind == "child":
            child = subprocess.Popen([sys.executable, "-c", CHILD, os.path.abspath(step[1])])
            with open(step[2], "w") as f:
                f.write(str(child.pid))
        elif kind == "pid":
            with open(step[1], "w") as f:
                f.write(str(os.getpid()))
        elif kind == "ready":
            open(step[1], "w").close()
        elif kind == "sleep":
            time.sleep(step[1])
        elif kind == "exit":
            sys.exit(step[1])


if __name__ == "__main__":
    main()
