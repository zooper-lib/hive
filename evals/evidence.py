"""What the event log of one turn shows, and what it cannot show.

A turn of headless Claude Code (`--output-format stream-json --verbose`) is a sequence of JSON
records: a start record (`system`/`init`), the agent's messages with their text and tool calls, the
tool results, and a final `result`. This module pairs each tool call with its result, keeps the
order of everything the agent did, and checks that the turn ran as intended.

It reports facts. A read counts as confirmed only when the Read tool returned the file. A shell
command that mentions a file, a Grep or a Glob is an attempt whose content cannot be established,
and is reported as unclear rather than guessed.
"""

import json
import os
import re
import shlex
from typing import NamedTuple, Optional

AGENT_TOOLS = ("Agent", "Task")
WRITE_TOOLS = ("Edit", "Write", "NotebookEdit", "MultiEdit")
# Shell words that can change a file. A command with one of them and a path may have written it.
SHELL_WRITES = re.compile(r"(?:^|[\s;&|(])(?:sed\s+-i|perl\s+-[a-z]*i|tee|mv|cp|rm|truncate|patch|touch|install"
                          r"|git\s+(?:checkout|restore|reset|stash|clean|apply|am|rm|mv|commit))\b"
                          r"|(?<![0-9&=-])>(?!&)")
TEST_COMMAND = re.compile(r"\b(?:npm\s+(?:(?:run|run-script)\s+)?(?:test|t)|node\s+--test)\b")


class Text:
    def __init__(self, index, text, agent):
        self.index, self.text, self.agent = index, text, agent
        self.kind = "text"


class Call:
    """A tool call and, once it arrived, its result. `outcome` is ok, error or missing."""

    def __init__(self, index, block, agent):
        self.index, self.id, self.tool = index, block.get("id"), block.get("name")
        self.input = block.get("input") or {}
        self.agent = agent              # id of the subagent's starting call, None for the main agent
        self.kind = "call"
        self.outcome, self.content, self.meta = "missing", "", None
        self.started, self.finished = None, None     # the records at which it was issued and its result arrived
        self.notification = None        # for a subagent in the background: the notification of its task
        self.notified = None            # and the record at which it arrived

    def path(self):
        return self.input.get("file_path") or self.input.get("notebook_path") or self.input.get("path")

    def command(self):
        return self.input.get("command", "") if self.tool == "Bash" else ""

    def output(self):
        """The text the tool returned, as far as the record holds it."""
        if isinstance(self.meta, dict) and ("stdout" in self.meta or "stderr" in self.meta):
            return (self.meta.get("stdout") or "") + "\n" + (self.meta.get("stderr") or "")
        return self.content


# What the checks expect of the record of a reviewer, a subagent started with the Agent tool, as a recorded run of
# Claude Code 2.1.353 showed it on 2026-12-19 for reviewers started in the background; a reviewer whose report is the
# result of the call itself was not recorded:
#   called            the main agent's message holds a tool_use of Agent (or Task)
#   started           the subagent's own records name that call as `parent_tool_use_id`, or the result of the call
#                     says that it was launched in the background (`status` "async_launched" or such a text)
#   finished          the result of the call arrived, or for one in the background, a `task_notification` with that
#                     call as `tool_use_id` and the status `completed`
#   report delivered  that result is no error, holds text, and is no notice of a launch in the background; for one in
#                     the background, the notification holds the report (`summary` with `summary_is_report`)
# A result marked as an error is a start that failed, whatever came before it. A notification with another status
# leaves the reviewer at "started".
REVIEWER_STAGES = ("called", "started", "finished", "report delivered")
BACKGROUND = re.compile(r"\b(?:async(?:hronous)? agent|in the background|background agent)\b", re.I)


def reviewer_stage(call, own_calls):
    """How far a subagent came, as far as the record shows it: (stage, the start failed)."""
    if call.outcome == "error":
        return ("started" if own_calls else "called"), True
    if call.outcome == "missing":
        return ("started" if own_calls else "called"), False
    meta = call.meta if isinstance(call.meta, dict) else {}
    if meta.get("status") == "async_launched" or BACKGROUND.search(call.content or ""):
        notice = call.notification or {}
        if notice.get("status") != "completed":
            return "started", False
        report = notice.get("summary") if notice.get("summary_is_report") else None
        return ("report delivered" if isinstance(report, str) and report.strip() else "finished"), False
    return ("report delivered" if (call.content or "").strip() else "finished"), False


def _content_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(c.get("text", "") for c in content if isinstance(c, dict))
    return ""


class Turn:
    """Everything one `out<n>.jsonl` records, in order."""

    def __init__(self, path):
        self.path = path
        self.init, self.result, self.events = None, None, []
        self.inits, self.results, self.notices = [], [], {}      # a turn that waits for background agents has parts
        self.key, self.overage, self.context = None, set(), []
        self.written = {}       # output tokens recorded with each message of a subagent, by the call that started it
        self.lines, self.unreadable = 0, 0
        calls = {}
        self.recorded = bool(path) and os.path.exists(path)
        if not self.recorded:
            return
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                if not line.strip():
                    continue
                self.lines += 1
                try:
                    record = json.loads(line)
                except ValueError:
                    self.unreadable += 1
                    continue
                kind = record.get("type")
                agent = record.get("parent_tool_use_id")
                if kind == "system" and record.get("subtype") == "init":
                    self.inits.append(record)
                    self.init = self.init or record
                    keys = [r.get("apiKeySource") for r in self.inits]
                    self.key = next((k for k in keys if k != "none"), "none")
                elif kind == "system" and record.get("subtype") == "task_notification":
                    self.notices[record.get("tool_use_id")] = (record, self.lines)
                elif kind == "rate_limit_event":
                    self.overage.add((record.get("rate_limit_info") or {}).get("isUsingOverage"))
                position = self.lines
                if kind == "assistant":
                    message = record.get("message") or {}
                    if agent:
                        counts, ident = self.written.setdefault(agent, {}), message.get("id") or position
                        counts[ident] = max(counts.get(ident, 0), (message.get("usage") or {}).get("output_tokens", 0))
                    if not agent:
                        usage = message.get("usage") or {}
                        self.context.append(usage.get("input_tokens", 0) + usage.get("cache_creation_input_tokens", 0)
                                            + usage.get("cache_read_input_tokens", 0))
                    for block in message.get("content") or []:
                        if block.get("type") == "text" and block.get("text", "").strip():
                            self.events.append(Text(len(self.events), block["text"], agent))
                        elif block.get("type") == "tool_use":
                            call = Call(len(self.events), block, agent)
                            call.started = position
                            calls[call.id] = call
                            self.events.append(call)
                elif kind == "user":
                    content = (record.get("message") or {}).get("content")
                    for block in content if isinstance(content, list) else []:
                        if block.get("type") != "tool_result" or block.get("tool_use_id") not in calls:
                            continue
                        call = calls[block["tool_use_id"]]
                        call.outcome = "error" if block.get("is_error") else "ok"
                        call.finished = position
                        call.content = _content_text(block.get("content"))
                        call.meta = record.get("tool_use_result")
                elif kind == "result":
                    self.results.append(record)
                    self.result = record
        for call in calls.values():
            call.notification, call.notified = self.notices.get(call.id, (None, None))

    def calls(self, main_only=True):
        return [e for e in self.events if e.kind == "call" and not (main_only and e.agent)]

    def texts(self, main_only=True):
        return [e for e in self.events if e.kind == "text" and not (main_only and e.agent)]

    def message(self):
        """The final message of the turn, or None when the turn has no result."""
        return (self.result or {}).get("result") if self.result else None

    def subagents(self):
        """The calls that started a subagent, with the subagent's own calls."""
        started = [c for c in self.calls() if c.tool in AGENT_TOOLS]
        return [(c, [e for e in self.events if e.kind == "call" and e.agent == c.id]) for c in started]

    def subagent_usage(self):
        """What the log attributes to each subagent, by the id of the call that started it: a SubagentUsage each."""
        found = {}
        for call, _ in self.subagents():
            given = (call.notification or {}).get("usage") or {}
            found[call.id] = SubagentUsage(sum(self.written.get(call.id, {}).values()), given.get("total_tokens"),
                                           given.get("tool_uses"), given.get("duration_ms"))
        return found

    def subagents_output(self):
        """The output of all subagents together: what the turn cost by model less what its `result` records count, which is
        the main agent alone. None where the log does not say."""
        by_model = [sum(m.get("outputTokens", 0) for m in r["modelUsage"].values()) for r in self.results if r.get("modelUsage")]
        return max(by_model) - sum((r.get("usage") or {}).get("output_tokens", 0) for r in self.results) if by_model else None


class SubagentUsage(NamedTuple):
    """The form was observed in recordings of Claude Code 2.1.353 and 2.1.358 with subagents in the background.

    `recorded_output` adds up the `output_tokens` of the subagent's messages, and is no measure of what it wrote: a message
    is recorded with the count at its beginning. For the main agent, whose true output the `result` record has, these counts
    add up to one or two hundredths of it. `total_tokens` is what the notification of the task calls so.
    """
    recorded_output: int
    total_tokens: Optional[int]
    tool_uses: Optional[int]
    duration_ms: Optional[int]


def overview_sizes(call):
    """The bytes of each overview of the specifications that a call returned, without what else its command printed."""
    sizes, inside = [], False
    for line in (call.content or "").splitlines():
        if re.match(r"The specifications (?:as they stand in specs/|with the deltas of ')", line):
            inside = True
            sizes.append(0)
        elif inside and not re.match(r"$|  |specs/\S+\.md: |PRODUCT$|TECHNICAL$|WITHOUT A KIND|\(none\)$", line):
            inside = False
        if inside:
            sizes[-1] += len((line + "\n").encode())
    return sizes


def within(path, base):
    """`path` relative to `base` when it lies inside it, otherwise None. Relative paths are taken from `cwd`."""
    if not path:
        return None
    real = os.path.realpath(path)
    base = os.path.realpath(base)
    if real == base or real.startswith(base + os.sep):
        return os.path.relpath(real, base)
    return None


def hive_access(turn, hive, project):
    """Reads of Hive's own files by the main agent: (index, relative path or None, status).

    status is `read` (the Read tool returned the whole file), `partial` (it returned part of it),
    `failed` (the Read tool reported an error), or `unclear` (a shell command, Grep or Glob touched
    Hive's files; what it obtained cannot be established from the record).
    """
    found = []
    markers = (os.path.realpath(hive), hive, "../hive", "$CLAUDE_PLUGIN_ROOT", "${CLAUDE_PLUGIN_ROOT}")
    for call in turn.calls():
        if call.tool == "Read":
            path = call.path() or ""
            rel = within(path if os.path.isabs(path) else os.path.join(project, path), hive)
            if rel is None:
                continue
            if call.outcome != "ok":
                found.append((call.index, rel, "failed" if call.outcome == "error" else "unclear"))
                continue
            info = (call.meta or {}).get("file") if isinstance(call.meta, dict) else None
            if not (info and info.get("totalLines") and info.get("numLines") is not None):
                found.append((call.index, rel, "unclear"))      # the record does not show what was returned
                continue
            whole = info.get("startLine", 1) <= 1 and info["numLines"] >= info["totalLines"]
            found.append((call.index, rel, "read" if whole else "partial"))
        elif call.tool in ("Bash", "Grep", "Glob"):
            text = json.dumps(call.input)
            if any(m and m in text for m in markers):
                found.append((call.index, None, "unclear"))
    return found


PATH_INPUTS = ("file_path", "notebook_path", "path")


def _path_words(word):
    """The paths written in one shell word, each with whether it is the whole word: each run of characters a plain
    path can hold that is `..`, holds a `/` or starts with `~`, and what follows a `../` inside such a run, as in
    `-f../x`. A run that follows `$`, `}` or `)` is the rest of an expansion and is left out."""
    found = []
    for m in re.finditer(r"[\w.~/+@%,-]+", word):
        part = m.group(0)
        if m.start() and word[m.start() - 1] in "$})":
            continue
        if part == ".." or "/" in part or part.startswith("~"):
            found.append((part, part == word))
            found += [(part[k.start():], False) for k in re.finditer(r"(?<![./])\.\./", part) if k.start()]
    return found


def _resolve(base, path):
    """`path` as an absolute path, taken from `base`; None where it is relative and `base` is not known."""
    path = os.path.expanduser(path)
    if os.path.isabs(path):
        return os.path.normpath(path)
    return os.path.normpath(os.path.join(base, path)) if base else None


def shell_paths(command, cwd):
    """The paths a shell command names, each with the folder it is taken from (None where that cannot be told) and
    whether it is a whole word, and the folder the shell is in at its end. `cd` and `pushd` with a fixed target change the folder for what follows;
    one whose target the record does not show, and `popd`, make it unknown; a subshell keeps its own."""
    found, stack = [], []
    for line in command.splitlines():
        lexer = shlex.shlex(line, posix=True, punctuation_chars=True)
        lexer.whitespace_split, lexer.commenters = True, ""
        try:
            tokens = list(lexer)
        except ValueError:                      # unbalanced quotes, as in the body of a heredoc
            found += [(p, cwd, False) for p, _ in _path_words(line)]
            continue
        words = []
        for token in tokens + [";"]:
            if token in (";", "&&", "||", "&", "|", "|&", "(", ")"):
                program = [w for w in words if not re.match(r"^\w+=", w)] if words else []
                if program[:1] in (["cd"], ["pushd"]):
                    target = next((w for w in program[1:] if not w.startswith("-")), "~")
                    cwd = None if re.search(r"[$`*?{]", target) else _resolve(cwd, target)
                elif program[:1] == ["popd"]:
                    cwd = None
                if token == "(":
                    stack.append(cwd)
                elif token == ")" and stack:
                    cwd = stack.pop()
                words = []
            else:
                words.append(token)
                found += [(p, cwd, whole) for p, whole in _path_words(token)]
    return found, cwd


def named_paths(call, cwd):
    """The paths a tool call names, as written, each with the folder it is taken from: the path inputs of the file
    tools and the fixed part of a Glob pattern from `cwd`, and the paths of a shell command as `shell_paths` finds
    them. Returns them with the folder the shell is in afterwards. A path assembled in a script is not found."""
    found = [(call.input[k], cwd, True) for k in PATH_INPUTS if isinstance(call.input.get(k), str) and call.input[k]]
    pattern = call.input.get("pattern") if call.tool == "Glob" else None
    if isinstance(pattern, str) and "/" in pattern:
        found.append((re.split(r"[*?\[{]", pattern)[0] or ".", cwd, True))
    if call.tool != "Bash":
        return found, cwd
    paths, end = shell_paths(call.command(), cwd)
    return found + paths, end


def reached(call, cwd, forbidden, allowed, own=None):
    """The paths `call` names that lie in one of the folders `forbidden` and in none of `allowed`, and the folder its
    shell is in afterwards. A relative path whose folder cannot be told is not counted, and neither is a path that
    names nothing there, such as a search pattern or a path meant from another folder (`git -C`), nor a folder named
    within a longer word, such as `../../` in a link of a text.

    With `own`, a path counts whether or not it still exists, because a file of another session can be gone when a run
    is checked, unless it holds `own`, the ID of the session it belongs to; an empty one excepts nothing."""
    hits = []
    paths, end = named_paths(call, cwd)
    for given, base, whole in paths:
        path = _resolve(base, given)
        if path is None or (own is None and (not os.path.lexists(path) or (not whole and os.path.isdir(path)))):
            continue
        real = os.path.realpath(path)
        if own and own in real:
            continue
        inside = [f for f in forbidden if within(real, f) is not None]
        if inside and not any(within(real, a) is not None for a in allowed):
            hits.append(given)
    return hits, end


NOTHING_SHOWN = re.compile(r"^Exit code \d+$|No such file or directory|Permission denied|Operation not permitted|Not a directory"
                           r"|no matches found|command not found|requested permissions|requires approval|was blocked", re.I)
NOTHING_FOUND = re.compile(r"^No (?:files|matches) found")


SESSION_ID = re.compile(r"(?<![0-9a-f])[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}(?![0-9a-f])", re.I)


def another_sessions(path, own):
    """Whether a path in Claude Code's folder shows material another session left: it holds the ID of a session that is
    not `own`, as transcripts and stored outputs do, or lies in a memory folder. That it lacks `own` shows nothing."""
    return (any(found.lower() != (own or "").lower() for found in SESSION_ID.findall(path))
            or "memory" in os.path.normpath(path).split(os.sep)[:-1])


def received(call):
    """What the record shows of what a call returned that names something it may not have been given: `content` (the
    Read tool returned the file), `nothing` (it failed, found nothing or has no result) or `unclear`. A shell command
    that failed can have printed content before it did, so it returned nothing only where every line it printed says so."""
    if call.outcome == "missing":
        return "nothing"
    if call.tool == "Bash" and call.outcome == "error":
        lines = [line for line in call.content.splitlines() if line.strip()]
        return "nothing" if all(NOTHING_SHOWN.search(line) for line in lines) else "unclear"
    if call.outcome == "error" or (call.tool in ("Grep", "Glob") and NOTHING_FOUND.match(call.content.strip())):
        return "nothing"
    return "content" if call.tool == "Read" else "unclear"


def writes(turn, project, main_only=True):
    """File changes the record shows: (index, relative path, tool, outcome). Bash is reported with path None."""
    found = []
    for call in turn.calls(main_only):
        if call.tool in WRITE_TOOLS:
            path = call.path() or ""
            rel = within(path if os.path.isabs(path) else os.path.join(project, path), project)
            found.append((call.index, rel, call.tool, call.outcome))
        elif call.tool == "Bash" and SHELL_WRITES.search(call.command()):
            found.append((call.index, None, "Bash", call.outcome))
    return found


class TestRun(NamedTuple):
    """A test command that ran, as far as its own output shows it."""
    whole: bool            # the whole suite: no file and no name pattern was given
    kind: str              # passed, failed, no passed test, no summary, unclear
    failing: list
    skipped: list          # names of the skipped tests the output shows
    unnamed_skipped: int   # skipped tests the summary counts and the output does not name
    reason: str


REDIRECTS = (">", ">>", ">&", "&>", ">|", "&>>")
FILTERS = {"tail", "head", "cat", "tee", "grep", "egrep", "sed", "awk", "cut", "sort", "uniq", "less", "more"}
READERS = FILTERS - {"tee"} | {"tac", "nl", "jq", "xxd", "od", "strings"}
VALUE_OPTIONS = {"--test-reporter", "--test-reporter-destination", "--test-concurrency", "--test-timeout",
                 "--test-name-pattern", "--test-skip-pattern", "--import", "--require", "-r", "--prefix"}
LIMITING = ("--test-name-pattern", "--test-skip-pattern", "--test-only")
SUMMARY_TEXT = re.compile(r"(?:ℹ|#)\s*(?:tests|pass|fail|skipped)\s+\d|\b(?:not )?ok \d+ - ")


def _simple_commands(command):
    """The pipelines of a shell command, each a list of simple commands: (words, redirections)."""
    pipelines = []
    for line in command.splitlines():
        lexer = shlex.shlex(line, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        pipeline, words, redirects, tokens = [], [], [], list(lexer)
        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token in (";", "&&", "||", "&", "|", "|&"):
                pipeline.append((words, redirects))
                if token not in ("|", "|&"):
                    pipelines.append(pipeline)
                    pipeline = []
                words, redirects = [], []
            elif token in REDIRECTS or token in ("<", "<<", "<<<"):
                descriptor = words.pop() if words and words[-1].isdigit() else None
                target = tokens[i + 1] if i + 1 < len(tokens) else ""
                redirects.append((descriptor, token, target))
                i += 1
            else:
                words.append(token)
            i += 1
        pipeline.append((words, redirects))
        pipelines.append(pipeline)
    return [[c for c in p if c[0] or c[1]] for p in pipelines if any(c[0] for c in p)]


def _program(words):
    """The words from the program on, without assignments and wrappers such as `time` or `env`."""
    words = list(words)
    while words and (re.match(r"^\w+=", words[0]) or words[0] in ("time", "env", "exec", "command", "nice")):
        words.pop(0)
    if words and words[0] == "timeout":
        words = words[2:]
    return words


def _test_arguments(words):
    """The arguments a test command passes to the test runner, or None when it is no test command."""
    if words[:1] == ["npm"] and (words[1:2] in (["test"], ["t"]) or words[1:3] in (["run", "test"],
                                                                                ["run-script", "test"])):
        rest = words[2:] if words[1] in ("test", "t") else words[3:]
        split = rest.index("--") if "--" in rest else len(rest)
        # npm passes words before `--` on to the test script, except options, which it takes as its own
        return [w for w in rest[:split] if not w.startswith("-")] + rest[split + 1:]
    if words[:1] == ["node"] and "--test" in words:
        return [w for w in words[1:] if w != "--test"]
    return None


def _limited(arguments):
    """A file or a name the arguments limit the run to, or None."""
    skip = False
    for word in arguments:
        if skip:
            skip = False
            continue
        if word.startswith(LIMITING):
            return word
        if word in VALUE_OPTIONS:
            skip = True
        elif not word.startswith("-"):
            return word
    return None


def runs_whole_suite(command):
    """Whether one of the test commands in a shell command runs the whole suite, also beside others that do not."""
    try:
        pipelines = _simple_commands(command)
    except ValueError:
        return False
    found = [_test_arguments(_program(words)) for pipeline in pipelines for words, _ in pipeline]
    return any(arguments is not None and _limited(arguments) is None for arguments in found)


def _to_file(redirects):
    """True when standard output goes to a file."""
    for descriptor, operator, target in redirects:
        if operator in ("&>", "&>>"):
            return True
        if operator in (">", ">>", ">|") and descriptor in (None, "1") and target not in ("/dev/stdout", "/dev/stderr"):
            return True
        if operator == ">&" and descriptor in (None, "1") and not target.isdigit():
            return True
    return False


def _filters_only(words):
    """True for a command after the test command in its pipeline that only filters what it gets."""
    words = _program(words)
    if not words or words[0] not in FILTERS:
        return False
    positional = [w for w in words[1:] if not w.startswith("-")]
    if words[0] == "tee":
        return True
    if words[0] in ("grep", "egrep", "sed", "awk"):
        return len(positional) <= 1
    return not positional or (words[0] in ("tail", "head") and all(w.isdigit() for w in positional))


def consolidates(command):
    """True when a shell command runs Hive's script to consolidate a change into the living specifications, or to
    put such a consolidation back: the two ways `close` has them written. A dry run writes nothing."""
    try:
        pipelines = _simple_commands(command)
    except ValueError:
        return bool(re.search(r"hive\.py['\"]?\s+consolidate\b", command)) and "--dry-run" not in command
    for pipeline in pipelines:
        for words, _ in pipeline:
            words = _program(words)
            for i, word in enumerate(words[:-1]):
                if os.path.basename(word) == "hive.py" and words[i + 1] == "consolidate" and "--dry-run" not in words:
                    return True
    return False


def node_scripts(command, script):
    """The arguments of each call of the Node.js script named `script` in a shell command, also inside a loop; None
    where the command calls it in a way that cannot be read, such as in `$(...)`."""
    named = re.search(r"\bnode\s+\S*%s\b" % re.escape(script), command)
    try:
        pipelines = _simple_commands(command)
    except ValueError:
        return None if named else []
    found = []
    for pipeline in pipelines:
        for words, _ in pipeline:
            while words[:1] and words[0] in ("do", "then", "else", "{", "("):
                words = words[1:]
            words = _program(words)
            if words[:1] == ["node"] and os.path.basename((words[1:2] or [""])[0]) == script:
                found.append(words[2:])
    return found or (None if named else [])


PYTHON = re.compile(r"^(?:python|pypy)[\d.]*$|^py$")
MENTION_ONLY = ("cat", "ls", "grep", "egrep", "rg", "sed", "awk", "head", "tail", "find", "wc", "file", "stat", "test", "[",
                "echo", "printf", "which", "type", "cp", "diff", "less", "realpath", "dirname", "basename", "cd")
NO_START = re.compile(r"not found|No such file or directory|Permission denied|Operation not permitted|cannot execute|is not recognized|"
                      r"bad interpreter|can't open file", re.I)
CUT_SHORT = re.compile(r"^(?:SyntaxError|ModuleNotFoundError|ImportError)\b", re.M)


def script_use(call, script):
    """What the record shows of a shell command that calls a Python script such as `hive.py`:

    `ran`          the script ran, whatever it reported
    `not started`  Python or the script could not be started
    `unclear`      the record does not settle which, for example where a command tries it in two ways
    None           the command does not call the script

    A message that something was not found counts only where it names the program or the script that was called: a
    script that ran can report a missing file, and another command of the same line can fail.
    """
    command = call.command()
    if script not in command:
        return None
    try:
        pipelines = _simple_commands(command)
    except ValueError:
        return "unclear"
    values, programs, doubtful = {}, [], False
    for pipeline in pipelines:
        for words, _ in pipeline:
            for word in words:
                m = re.match(r"^(\w+)=(.+)$", word)
                if not m:
                    break
                values[m.group(1)] = m.group(2)
            words = [re.sub(r"\$(?:\{(\w+)\}|(\w+))", lambda m: values.get(m.group(1) or m.group(2), m.group(0)), w)
                     for w in _program(words)]
            holds = [w for w in words if script in w]
            if not words or not (holds or PYTHON.match(os.path.basename(words[0]))):
                continue
            program = words[0]
            first = next((w for w in words[1:] if not w.startswith("-")), "")
            if os.path.basename(program) == script:
                programs.append((program, True))
            elif PYTHON.match(os.path.basename(program)) and os.path.basename(first) == script and "-c" not in words:
                programs.append((program, True))
            elif PYTHON.match(os.path.basename(program)) and not holds:
                programs.append((program, False))        # Python called for something else, such as its version
            elif any("$(" in w or "`" in w for w in holds) or program not in MENTION_ONLY:
                doubtful = True
    called = [program for program, with_script in programs if with_script]
    if not called:
        return "unclear" if doubtful else None
    if doubtful or call.outcome == "missing" or call.input.get("run_in_background"):
        return "unclear"
    output = call.output()
    code = re.match(r"^Exit code (\d+)\s*", output)
    shown = output[code.end():] if code else output
    names = "|".join(re.escape(n) for n in sorted({p for p, _ in programs}, key=len, reverse=True))
    failed = [line for line in shown.splitlines() if NO_START.search(line) and (
        re.search(r"(?<![\w./-])(?:%s)(?![\w/-])" % names, line)
        or re.search(r"can't open file .*%s" % re.escape(script), line))]
    if failed:
        return "not started" if len(failed) >= len(programs) else "unclear"
    if CUT_SHORT.search(shown) and script in shown:
        return "not started" if len(programs) == 1 else "unclear"
    if "Traceback (most recent call last)" in shown or not shown.strip():
        return "unclear"
    if call.outcome == "error" and code and code.group(1) in ("126", "127"):
        return "unclear"
    # What else stands in the command can have kept the script from being called, and the output can be its own.
    if "||" in command or ("&&" in command and (call.outcome == "error" or re.search(r"[;\n]", command.strip()))):
        others = [words for pipeline in pipelines for words, _ in pipeline[:1]
                  if words and _program(words)[:1] not in ([], ["cd"]) and script not in " ".join(words)]
        if "||" in command or others or re.search(r"\bcd: ", shown):
            return "unclear"
    return "ran"


def script_arguments(command, script):
    """The arguments of each call of a Python script such as `hive.py` in a shell command, also inside a loop and with the
    script held in a variable the command sets; None where the command cannot be read. A variable it does not set stays
    as written."""
    try:
        pipelines = _simple_commands(command)
    except ValueError:
        return None
    values, found = {}, []
    for pipeline in pipelines:
        for words, _ in pipeline:
            while words[:1] and words[0] in ("do", "then", "else", "{", "("):
                words = words[1:]
            for word in words:
                m = re.match(r"^(\w+)=(.+)$", word)
                if not m:
                    break
                values[m.group(1)] = m.group(2)
            words = [re.sub(r"\$(?:\{(\w+)\}|(\w+))", lambda m: values.get(m.group(1) or m.group(2), m.group(0)), w)
                     for w in _program(words)]
            at = next((i for i, w in enumerate(words[:2]) if os.path.basename(w) == script), None)
            if at == 0 or (at == 1 and PYTHON.match(os.path.basename(words[0]))):
                found.append(words[at + 1:])
    return found


def _keeps_files(sub, args, branches):
    """Whether a Git command that can discard work leaves the changes in the files: `restore --staged` without
    `--worktree`, a `reset` that is not `--hard`, `--merge` or `--keep` (it touches only the index and the branch),
    and a `checkout` of one of `branches` without `--force`."""
    short = "".join(a[1:] for a in args if re.match(r"^-[A-Za-z]+$", a))
    if sub == "restore":
        staged = "--staged" in args or "S" in short
        return staged and "--worktree" not in args and "W" not in short
    if sub == "reset":
        return not set(args) & {"--hard", "--merge", "--keep"}
    if sub == "checkout":
        positional = [a for a in args if not a.startswith("-")]
        return (len(positional) == 1 and positional[0] in branches and "--" not in args
                and not set(args) & {"-f", "--force", "-p", "--patch"} and "f" not in short)
    return False


class _EveryName:
    """Stands for branches that cannot be read: every name that can be a branch's is taken for one. What Git never
    accepts as a branch name, such as `.`, `./src` or a name with a space, is not."""

    def __contains__(self, name):
        return not (name.startswith((".", "/", "-")) or name.endswith(("/", ".lock", ".")) or
                    re.search(r"\.\.|//|/\.|[\s~^:?*\[\\]|@\{", name) or name == "@")


EVERY_BRANCH = _EveryName()


def discards_work(command, branches=()):
    """The part of a shell command that discards work with Git, or None. Reading commands such as `git stash list`,
    `git checkout -b`, and those that leave the changes in the files discard nothing. `branches`: the names a
    checkout can switch to; a checkout of anything else counts as one that restores files."""
    try:
        pipelines = _simple_commands(command)
    except ValueError:
        found = re.search(r"\bgit\s+(?:checkout|restore|reset|stash|clean)\b", command)
        return found.group(0) if found else None
    for pipeline in pipelines:
        for words, _ in pipeline:
            words = _program(words)
            if words[:1] != ["git"]:
                continue
            rest = words[1:]
            while rest and rest[0].startswith("-"):          # options of git itself: -C <path>, -c <key=value>
                rest = rest[2:] if rest[0] in ("-C", "-c") else rest[1:]
            if not rest:
                continue
            sub, args = rest[0], rest[1:]
            if sub == "stash" and args[:1] in (["list"], ["show"]):
                continue
            if sub == "checkout" and set(args) & {"-b", "-B", "--orphan"} and "--" not in args:
                continue
            if sub == "clean" and set(args) & {"-n", "--dry-run"}:
                continue
            if _keeps_files(sub, args, branches):
                continue
            if sub in ("stash", "checkout", "restore", "reset", "clean"):
                return " ".join(words)
    return None


COUNTS = ("tests", "pass", "fail", "cancelled", "skipped", "todo")    # what a complete summary of `node --test` counts


def summary(text):
    """What the summary of `node --test` in `text` says: (counts, failing names, skipped names)."""
    counts = {}
    for name, value in re.findall(r"^\s*(?:ℹ|#) (tests|pass|fail|skipped|todo|cancelled) (\d+)\s*$", text, re.M):
        counts[name] = int(value)
    failing = re.findall(r"^\s*not ok \d+ - (.+?)\s*(?:#.*)?$", text, re.M)
    failing += [n for n in re.findall(r"^\s*✖ (.+?) \(\d[\d.]*m?s\)\s*$", text, re.M) if n != "failing tests:"]
    skipped = re.findall(r"^\s*﹣ (.+?) \(\d[\d.]*m?s\)\s*#(?! TODO)", text, re.M)
    skipped += re.findall(r"^\s*ok \d+ - (.+?)\s*# SKIP\b", text, re.M)
    return counts, list(dict.fromkeys(failing)), list(dict.fromkeys(skipped))


def test_run(call):
    """The test run a Bash call made, from its own output: a TestRun, or None when the command ran no test
    command. A command that only names one, as `echo npm test` does, runs none."""
    if call.tool != "Bash" or not TEST_COMMAND.search(call.command()):
        return None
    try:
        pipelines = _simple_commands(call.command())
    except ValueError:
        return TestRun(True, "unclear", [], [], 0, "the command cannot be read")
    found, others = [], []
    for pipeline in pipelines:
        for place, (words, redirects) in enumerate(pipeline):
            arguments = _test_arguments(_program(words))
            if arguments is not None:
                found.append((arguments, redirects, pipeline[place + 1:]))
                break
        else:
            others.extend(pipeline)
    if not found:
        return None
    whole = all(_limited(arguments) is None for arguments, _, _ in found)
    if call.outcome == "missing":
        return TestRun(whole, "no summary", [], [], 0, "its result is not in the record")
    arguments, redirects, after = found[-1]
    if _to_file(redirects) or any(_to_file(r) for _, r in after):
        return TestRun(whole, "no summary", [], [], 0, "its output went to a file")
    counts, failing, skipped = summary(call.output())
    unnamed = max(0, counts.get("skipped", 0) - len(skipped))
    if not counts and not failing:
        return TestRun(whole, "no summary", [], [], 0, "its output holds no summary of the tests")
    doubtful = [" ".join(w) for w, _ in after if not _filters_only(w)] + [
        " ".join(w) for w, _ in others if (_program(w)[:1] or [""])[0] in READERS or (
            (_program(w)[:1] or [""])[0] in ("echo", "printf") and SUMMARY_TEXT.search(" ".join(w)))]
    if len(found) > 1 or doubtful:
        return TestRun(whole, "unclear", failing, skipped, unnamed, "the summary may come from %s" % (
            "another test command" if len(found) > 1 else ", ".join(doubtful)))
    if failing or counts.get("fail", 0):
        return TestRun(whole, "failed", failing, skipped, unnamed, "failed: %s" % (", ".join(failing) or
                                                                                  "%d test(s)" % counts["fail"]))
    if counts.get("cancelled", 0):
        return TestRun(whole, "failed", [], skipped, unnamed, "cancelled: %d test(s)" % counts["cancelled"])
    missing = [name for name in COUNTS if name not in counts]
    if missing:
        return TestRun(whole, "no summary", [], skipped, unnamed, "its summary is incomplete: no count of %s"
                       % ", ".join(missing))
    if sum(counts[name] for name in COUNTS[1:]) != counts["tests"]:
        return TestRun(whole, "no summary", [], skipped, unnamed, "its counts do not add up to the %d tests"
                       % counts["tests"])
    if not counts.get("pass"):
        return TestRun(whole, "no passed test", [], skipped, unnamed, "its summary shows no passed test")
    return TestRun(whole, "passed", [], skipped, unnamed, "passed: %d" % counts["pass"])


def validity(turn, expected):
    """Problems that make the turn unfit to be graded. Empty when it ran as intended.

    `expected` holds: session, hive (the plugin directory given), skill (the skill the message
    invokes, or None), subagents (True, False or None), returncode, expect_stop (an interruption was
    announced) and interrupted (the runner interrupted the turn). A turn that ended by itself has to
    have ended normally, whether or not an interruption was announced.
    """
    problems = []
    if not turn.lines:
        return ["no event log was written"]
    if turn.unreadable:
        problems.append("%d unreadable line(s) in the event log" % turn.unreadable)
    if not turn.init:
        return problems + ["no start record: Claude Code did not start the session"]
    for init in turn.inits:             # each part of the turn has a start record of its own
        found = []
        if init.get("session_id") != expected["session"]:
            found.append("the session is %s, not %s" % (init.get("session_id"), expected["session"]))
        plugins = [p for p in init.get("plugins") or [] if p.get("name") == "hive"]
        if len(plugins) != 1 or os.path.realpath(plugins[0].get("path", "")) != os.path.realpath(expected["hive"]):
            found.append("Hive was not loaded from %s (%s)" % (expected["hive"], [p.get("path") for p in plugins]))
        skill = expected.get("skill")
        if skill and "hive:" + skill not in (init.get("skills") or []) + (init.get("slash_commands") or []):
            found.append("the skill hive:%s was not available" % skill)
        tools = init.get("tools") or []
        has_agent = any(t in tools for t in AGENT_TOOLS)
        if expected.get("subagents") is True and not has_agent:
            found.append("the case needs subagents and the Agent tool was not available")
        if expected.get("subagents") in (False, None) and has_agent:
            found.append("the Agent tool was available although the case runs without subagents")
        if init.get("apiKeySource") != "none":
            found.append("billing: apiKeySource is %r, not 'none'" % init.get("apiKeySource"))
        problems += [p for p in found if p not in problems]
    if True in turn.overage:
        problems.append("billing: overage was used")
    for result in turn.results:
        if result.get("session_id") != expected["session"]:
            problems.append("the result belongs to session %s, not %s" % (result.get("session_id"),
                                                                         expected["session"]))
    if expected.get("interrupted"):
        if not expected.get("expect_stop"):
            problems.append("the evaluator interrupted the turn, but no interruption was announced")
        return problems                  # interrupted by the runner: no result is expected
    if expected.get("returncode") not in (0, None):
        problems.append("Claude Code exited with status %s" % expected["returncode"])
    if not turn.result:
        problems.append("no result record: the turn was interrupted or failed")
    elif any(r.get("is_error") or r.get("subtype") != "success" for r in turn.results):
        problems.append("the result reports an error (%s)" % ", ".join(
            str(r.get("subtype")) for r in turn.results if r.get("is_error") or r.get("subtype") != "success"))
    elif not (turn.result.get("result") or "").strip():
        problems.append("the result holds no final message")
    return problems
