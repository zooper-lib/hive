#!/usr/bin/env python3
"""Hive specification tooling.

Deterministic operations on a project's Hive artifacts:

  status [change]            facts read from ideas/ and changes/; changes nothing
  assign <change>            complete the deltas of a change: IDs, targets, starting points
  assign --living            add the missing IDs to the living specifications
  validate [change]          does each delta fit? Without a change: the whole collection
  project <change> [spec]    the specifications as they stand with the change carried out
  consolidate <change>       carry the deltas out on the living specifications
  related [change|ID]        places that name what a change alters, or what refers to an element
  withdraw <staged unit>     remove the written part of an interrupted migration unit

The format is defined in docs/specification-format.md, which stays the authority.
Run from the root of the project, or pass --root. Needs Python 3.8+, nothing else.

The tool reports facts and carries out operations. It does not judge whether a
change is ready, complete or correct, and only `assign` writes into a change folder.
"""

import argparse
import copy
import difflib
import json
import os
import re
import secrets
import signal
import sys
import threading
import unicodedata

ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"      # Crockford Base32
BODY = "[0-9A-HJKMNP-TV-Z]{12}"
RE_HEADING = re.compile(r"^(#{1,6}) +(.*?)\s*$")
RE_REQ = re.compile(r"^Requirement:\s*(.+)$")
RE_SCN = re.compile(r"^(?:(ADDED|MODIFIED|RENAMED|REMOVED) )?Scenario:\s*(.+)$")
RE_RATIONALE_OP = re.compile(r"^(ADDED|MODIFIED|REMOVED) Rationale\b\s*(.*)$")
RE_NORMATIVE = re.compile(r"\b(SHALL|MUST)\b")
RE_TASK = re.compile(r"^- \[([ xX])\] (.*)$")
RE_FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
RE_BULLET = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s")
RE_ID = re.compile(r"^(SPEC|REQ|SCN|DELTA)-%s$" % BODY)
RE_ANY_ID = re.compile(rb"\b(?:SPEC|REQ|SCN|DELTA)-%s\b" % BODY.encode())
RE_ID_AT_END = re.compile(r"^(.*?)\s*\[((SPEC|REQ|SCN|DELTA)-%s)\]$" % BODY)
RE_PREFIX = re.compile(r"^(SPEC|REQ|SCN|DELTA)-", re.I)
RE_BRACKETS_AT_END = re.compile(r"^(.*?)\s*\[([^\[\]]*)\]$")
RE_BODY = re.compile(r"(?<![^\W_])%s(?![^\W_])" % BODY)
RE_REFERENCE = re.compile(r"\[((?:SPEC|REQ|SCN|DELTA)-[^\[\]\n]*)\]")
RE_META = re.compile(r"^\*\*(Creates|Target|Depends on):\*\*[ \t]*(.*?)\s*$")
RE_LABEL = re.compile(r"^\*\*(Before|After|Reason):\*\*(?: ?(.*))?$", re.S)
RE_LATE_LABEL = re.compile(r"^\*\*(Before|After|Creates|Target|Depends on):\*\*")
RE_EARLIER = re.compile(r"^\s*\*\*(To|Reason)\*\*:")
RE_RATIONALE = re.compile(r"^\*\*Rationale:\*\*[ \t]?")
RE_LIST = re.compile(r"^ {0,3}(?:[-*+] )?\*\*References:\*\*")
RE_STAGED = re.compile(r"^\..+\.hive-migrate$")
KIND = {"SPEC": "specification", "REQ": "requirement", "SCN": "scenario", "DELTA": "operation"}


class HiveError(Exception):
    """A problem that stops the command, as opposed to a finding it reports."""


class Problem(str):
    """A finding, with the kind of problem it is where a command has to tell them apart."""

    def __new__(cls, text, kind=""):
        self = super().__new__(cls, text)
        self.kind = kind
        return self


# ---------------------------------------------------------------- text helpers

def to_lines(text):
    lines = text.split("\n")
    last = lines.pop()
    return [line + "\n" for line in lines] + ([last + "\n"] if last else [])


def eol_of(lines):
    return "\r\n" if lines and lines[0].endswith("\r\n") else "\n"


def with_eol(lines, eol):
    return [line.rstrip("\r\n") + eol for line in lines]


def bare(line):
    return line.rstrip("\r\n")


def blank(line):
    return not line.strip(" \t\r\n")


def fences(lines):
    """For each line whether it belongs to a fenced code block, its fences included."""
    out, fence = [], None
    for line in lines:
        m = RE_FENCE.match(bare(line))
        if fence:
            out.append(True)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
                fence = None
        elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            fence = m.group(1)
            out.append(True)
        else:
            out.append(False)
    return out


def heading_levels(lines):
    """Level of each line as a heading (0 if none). Fenced code is not a heading."""
    levels = []
    for line, fenced in zip(lines, fences(lines)):
        m = None if fenced else RE_HEADING.match(line)
        levels.append(len(m.group(1)) if m else 0)
    return levels


def split_at(lines, level):
    """Split into the lines before the first heading of `level`, and (index, heading, body) for each."""
    pre, parts, current = [], [], None
    for index, (line, lvl) in enumerate(zip(lines, heading_levels(lines))):
        if lvl == level:
            current = (index, line, [])
            parts.append(current)
        elif current is None:
            pre.append(line)
        else:
            current[2].append(line)
    return pre, parts


def heading_text(line):
    return RE_HEADING.match(line).group(2)


def trimmed(lines):
    lines = list(lines)
    while lines and blank(lines[0]):
        lines.pop(0)
    while lines and blank(lines[-1]):
        lines.pop()
    return lines


def block(lines, eol="\n"):
    """A body with no blank lines at its edges, followed by exactly one blank line."""
    return with_eol(trimmed(lines), eol) + [eol]


def end_with_blank(lines, eol="\n"):
    if lines and not blank(lines[-1]):
        lines.append(eol)


def duplicates(names):
    seen, dup = set(), []
    for n in names:
        if n in seen and n not in dup:
            dup.append(n)
        seen.add(n)
    return dup


def bullets(lines):
    return [l for l in lines if l.startswith("- ") or l.startswith("* ")]


def without_code(lines):
    """The lines with everything in code blocks and inline code replaced by spaces."""
    out = [bare(l) for l in lines]
    fenced = fences(lines)
    in_list, before_blank, in_code = False, True, False
    for i, line in enumerate(out):
        if fenced[i]:
            out[i], before_blank, in_code = "", False, False
            continue
        if blank(line):
            before_blank = True
            continue
        indented = line.startswith(("    ", "\t"))
        in_code = indented and not in_list and (before_blank or in_code)
        if not indented:
            in_list = bool(RE_BULLET.match(line)) or (in_list and (not before_blank or line.startswith(" ")))
        before_blank = False
        if in_code:
            out[i] = ""
    # Inline code does not reach across paragraphs, list items or headings.
    start = 0
    for i in range(len(out) + 1):
        if i == len(out) or not out[i].strip() or RE_BULLET.match(out[i]) or out[i].startswith(("#", ">")):
            if i > start:
                text = re.sub(r"(?<![`\\])(`+)(?!`)(.+?)(?<!`)\1(?!`)",
                              lambda m: re.sub(r"[^\n]", " ", m.group(0)), "\n".join(out[start:i]), flags=re.S)
                out[start:i] = text.split("\n")
            start = i
    return out


# ------------------------------------------------------------------ identities

class Heading:
    """What a heading names: the name without an ID, and the ID or what is left of one."""

    def __init__(self, text, kinds):
        self.text, self.name, self.id, self.damage, self.held = text, text, None, None, None
        words = text.split()
        last = words[-1].strip("[]") if words else ""
        whole, brackets = RE_ID_AT_END.match(text), RE_BRACKETS_AT_END.match(text)
        if whole:
            self.name = whole.group(1)
            if whole.group(3) in kinds:
                self.id = whole.group(2)
            else:
                self.held = whole.group(2)
                self.damage = "an ID of the wrong kind"
        elif RE_PREFIX.match(last):
            self.name = " ".join(words[:-1]) if not brackets else brackets.group(1)
            self.damage = "a malformed ID"
        elif brackets and RE_BODY.search(brackets.group(2)):
            self.name = brackets.group(1)
            self.damage = "an ending that may be a damaged ID"

    @property
    def lacks(self):
        return self.id is None and self.damage is None


def id_problem(text, kinds):
    """Why `text` is not a well-formed ID of one of these kinds, or None."""
    if text.startswith("[") and text.endswith("]") and RE_ID.match(text[1:-1]):
        return "'%s' is written with brackets; an ID stands here without them" % text
    m = RE_ID.match(text)
    if not m:
        return "'%s' is not a well-formed ID" % text
    if m.group(1) not in kinds:
        return "'%s' is the ID of %s, and the ID of %s is needed here" % (
            text, _a(KIND[m.group(1)]), " or ".join(_a(KIND[k]) for k in kinds))
    return None


def _a(word):
    return ("an " if word[0] in "aeiou" else "a ") + word


def random_body():
    return "".join(secrets.choice(ALPHABET) for _ in range(12))


class Ids:
    """Assigns IDs that are used nowhere in specs/, changes/ and ideas/, folders with a dot included."""

    def __init__(self, project):
        self.used = set()
        for base in (project.specs, project.changes, project.ideas):
            for folder, _, files in os.walk(base):
                for name in files:
                    try:
                        with open(os.path.join(folder, name), "rb") as f:
                            self.used.update(m.decode() for m in RE_ANY_ID.findall(f.read()))
                    except OSError as error:
                        raise HiveError("%s cannot be read, so no new ID can be assigned: %s" % (name, error))

    def new(self, kind):
        while True:
            ident = "%s-%s" % (kind, random_body())
            if ident not in self.used:
                self.used.add(ident)
                return ident


def add_id(line, ident):
    """The heading with the ID after its text. What follows the text on the line stays."""
    text = line.rstrip()
    return "%s [%s]%s" % (text, ident, line[len(text):])


def named(kind, name, ident):
    return "%s '%s'%s" % (kind, name, " [%s]" % ident if ident else "")


# -------------------------------------------------------------- starting points

def content(text):
    """The lines that count when a starting point is compared: only the line endings LF and CRLF
    and blank lines at the beginning and the end make no difference."""
    lines = text.replace("\r\n", "\n").split("\n")
    while lines and blank(lines[0]):
        lines.pop(0)
    while lines and blank(lines[-1]):
        lines.pop()
    return lines


def write_before(text):
    """The lines that state `text` as the starting point of an operation."""
    lines = content(text)
    if len(lines) == 1 and lines[0] == lines[0].strip(" \t"):
        return ["**Before:** %s\n" % lines[0]]
    return ["**Before:**\n"] + ["> %s\n" % l if l else ">\n" for l in lines or [""]]


def read_quote(lines):
    """The text of a quotation at the beginning of `lines`, and how many lines it takes."""
    out = []
    for line in lines:
        if not line.startswith(">"):
            break
        text = bare(line)[1:]
        out.append(text[1:] if text.startswith(" ") else text)
    return "\n".join(out), len(out)


def _character(line, index):
    if index >= len(line):
        return "the end of the line"
    c = line[index]
    if 0xDC80 <= ord(c) <= 0xDCFF:
        return "a byte that is not UTF-8 (0x%02X)" % (ord(c) - 0xDC00)
    return {" ": "a space", "\t": "a tab", "\r": "a carriage return"}.get(
        c, "%s (U+%04X)" % (unicodedata.name(c, "a character without a name"), ord(c)))


def _unseen(line, index):
    return index >= len(line) or line[index].isspace() or not line[index].isprintable()


def hidden_differences(a, b, first, second):
    """Differences between two lists of lines that the texts as shown would not show."""
    def key(line):
        return "".join(c for c in line if not c.isspace() and c.isprintable())

    out = []
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, [key(l) for l in a], [key(l) for l in b],
                                                      autojunk=False).get_opcodes():
        pairs = min(a2 - a1, b2 - b1)
        for i in range(pairs):
            x, y = a[a1 + i], b[b1 + i]
            if x == y:
                continue
            at = next((n for n, (c, d) in enumerate(zip(x, y)) if c != d), min(len(x), len(y)))
            if _unseen(x, at) or _unseen(y, at):
                where = "line %d" % (a1 + i + 1) if a1 == b1 else "line %d (%s: line %d)" % (a1 + i + 1, second, b1 + i + 1)
                out.append("%s, column %d: %s has %s, %s has %s" % (
                    where, at + 1, first, _character(x, at), second, _character(y, at)))
        for lines, start, end, who in ((a, a1 + pairs, a2, first), (b, b1 + pairs, b2, second)):
            for i in range(start, end):
                if blank(lines[i]):
                    out.append("only %s has a blank line after line %d%s" % (
                        who, i, " ('%s')" % lines[i - 1].strip() if i and lines[i - 1].strip() else ""))
    return out


def difference(expected, found, first="Before", second="the specification", whole=True):
    """Both texts, and what of their difference cannot be seen. `whole`: the full texts, not only what differs."""
    a, b = content(expected), content(found)
    if whole:
        out = ["%s:" % first] + ["  | " + l for l in a] + ["%s:" % second] + ["  | " + l for l in b]
    else:
        out = []
        for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op != "equal":
                out += ["%s, line %d:" % (first, a1 + 1)] + ["  | " + l for l in a[a1:a2]]
                out += ["%s, line %d:" % (second, b1 + 1)] + ["  | " + l for l in b[b1:b2]]
    return out + hidden_differences(a, b, first, second)


# -------------------------------------------------------------- writing several files

class WriteFailed(Exception):
    pass


class _Interrupted(BaseException):
    pass


def _umask():
    mask = os.umask(0)
    os.umask(mask)
    return mask


def write_files(plan, prune=None):
    """Write or delete several files: all of them, or none when something fails that can be caught.

    `plan` holds (path, bytes), or (path, None) to delete the file. Every new text is on the disk before the
    first file is replaced, and files are deleted last. On an error, Ctrl-C or a signal that ends the process
    and can be caught, everything is put back and WriteFailed is raised. With `prune`, folders below it that a
    deletion leaves empty are removed. A process that is killed puts nothing back.
    """
    originals, temporary, created = {}, [], []
    state = {"writing": True}

    def caught(number, frame):
        if state["writing"]:        # not while files are put back, and not once everything is written
            raise _Interrupted(signal.Signals(number).name)

    handlers, failure = {}, None
    try:
        try:
            if threading.current_thread() is threading.main_thread():
                for name in ("SIGINT", "SIGTERM", "SIGHUP", "SIGBREAK"):
                    number = getattr(signal, name, None)
                    if number is not None and signal.getsignal(number) not in (signal.SIG_IGN, None):
                        handlers[number] = signal.getsignal(number)
                        signal.signal(number, caught)
            for path, _ in plan:
                originals[path] = None
                if os.path.isfile(path):
                    with open(path, "rb") as f:
                        originals[path] = f.read()
            staged = []
            for path, data in plan:
                if data is None:
                    continue
                folder = os.path.dirname(path)
                missing = []
                while not os.path.isdir(folder):
                    missing.append(folder)
                    folder = os.path.dirname(folder)
                for folder in reversed(missing):
                    created.append(folder)
                    os.mkdir(folder)
                tmp = os.path.join(os.path.dirname(path), ".hive-%s.tmp" % secrets.token_hex(8))
                temporary.append(tmp)
                with open(tmp, "xb") as f:
                    f.write(data)
                    f.flush()
                    os.fsync(f.fileno())
                os.chmod(tmp, os.stat(path).st_mode & 0o7777 if originals[path] is not None else 0o666 & ~_umask())
                staged.append((tmp, path))
            for tmp, path in staged:
                os.replace(tmp, path)
            for path, data in plan:
                if data is None:
                    os.remove(path)
            for path, data in plan:
                if data is None and os.path.exists(path):
                    raise HiveError("%s is still there" % path)
                if data is not None:
                    with open(path, "rb") as f:
                        if f.read() != data:
                            raise HiveError("%s does not hold what was written" % path)
            state["writing"] = False
        except BaseException as error:      # Ctrl-C and signals too: put everything back, then report
            state["writing"] = False
            failure = "it was interrupted (%s)" % (error.args[0] if error.args else "Ctrl-C") \
                if isinstance(error, (_Interrupted, KeyboardInterrupt)) else str(error) or type(error).__name__
            failure += _put_back(originals, temporary, created)
        if failure is None and prune:
            for path, data in plan:
                folder = os.path.dirname(path)
                while data is None and folder != prune and folder.startswith(prune + os.sep):
                    try:
                        os.rmdir(folder)        # only when it is empty
                    except OSError:
                        break
                    folder = os.path.dirname(folder)
    finally:
        for number, handler in handlers.items():
            signal.signal(number, handler)
    if failure is not None:
        raise WriteFailed(failure)


def _put_back(originals, temporary, created):
    """Undo what write_files did. Returns what to add to the report."""
    left = []
    for tmp in temporary:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            left.append(tmp)
    for path, data in originals.items():
        try:
            if data is None:
                if os.path.exists(path):
                    os.remove(path)
                continue
            if os.path.isfile(path):
                with open(path, "rb") as f:
                    if f.read() == data:
                        continue
            with open(path, "wb") as f:
                f.write(data)
        except OSError:
            left.append(path)
    for folder in reversed(created):
        if os.path.isdir(folder) and not os.listdir(folder):
            os.rmdir(folder)
    if left:
        return ". These could NOT be put back or removed: " + ", ".join(left)
    return ". Every file was put back as it was"


# ------------------------------------------------------------ living specification

class Scenario:
    def __init__(self, heading, head, body, at):
        self.heading, self.head, self.body, self.at = heading, head, body, at

    @property
    def name(self):
        return self.heading.name

    @property
    def id(self):
        return self.heading.id


class Requirement:
    def __init__(self, heading, head, body, scenarios, at):
        self.heading, self.head, self.scenarios, self.at = heading, head, scenarios, at
        self.lead, self.rationale = split_rationale(body)     # statement with its References list; rationale

    @property
    def name(self):
        return self.heading.name

    @property
    def id(self):
        return self.heading.id

    def scenario(self, name):
        for s in self.scenarios:
            if s.name == name:
                return s
        return None

    def body(self):
        out = self.lead + self.rationale
        for s in self.scenarios:
            out = out + [s.head] + s.body
        return out

    def lines(self):
        return [self.head] + self.body()


def split_rationale(lines):
    """The statement of a requirement with its References list, and the rationale from its label on."""
    for i, (line, fenced) in enumerate(zip(lines, fences(lines))):
        if not fenced and RE_RATIONALE.match(line):
            return lines[:i], lines[i:]
    return lines, []


def rationale_text(lines):
    return "".join([RE_RATIONALE.sub("", lines[0])] + lines[1:]) if lines else None


def rationale_lines(text, eol):
    lines = content(text)
    if RE_BULLET.match(lines[0]) or RE_FENCE.match(lines[0]) or lines[0][0] in " \t>|":
        return block(["**Rationale:**"] + lines, eol)
    return block(["**Rationale:** " + lines[0]] + lines[1:], eol)


class Spec:
    """A living specification. Text that no operation touches is kept as it is."""

    def __init__(self):
        self.bom, self.eol = "", "\n"
        self.pre = []               # lines before the first section, the title among them
        self.heading = None         # the title
        self.title_at = None        # its line in `pre`
        self.sections = []          # dicts: head, name, body | (intro, reqs)
        self.problems = []

    @property
    def title(self):
        return self.heading.name if self.heading else None

    @property
    def id(self):
        return self.heading.id if self.heading else None

    def section(self, name):
        for s in self.sections:
            if s["name"] == name:
                return s
        return None

    @property
    def reqs(self):
        return [r for s in self.sections for r in s.get("reqs", ())]

    def requirement(self, name):
        for r in self.reqs:
            if r.name == name:
                return r
        return None

    def purpose(self):
        s = self.section("Purpose")
        return s["body"] if s else None

    def elements(self):
        """(requirement or None, scenario or None, heading) for the title, each requirement and each scenario."""
        if self.heading:
            yield None, None, self.heading
        for r in self.reqs:
            yield r, None, r.heading
            for s in r.scenarios:
                yield r, s, s.heading

    def lacking(self):
        """What has no ID, in words. A damaged ID is not a missing one."""
        out = [] if self.heading else ["it has no title"]
        for r, s, heading in self.elements():
            if heading.lacks:
                out.append("scenario '%s' of '%s'" % (s.name, r.name) if s else
                           "requirement '%s'" % r.name if r else "the title '%s'" % heading.name)
        return out

    def texts(self):
        """(what, requirement or None, scenario or None, lines) for every text outside the headings."""
        yield "the text before the first section", None, None, \
            [l for i, l in enumerate(self.pre) if i != self.title_at]
        for s in self.sections:
            if "reqs" not in s:
                yield "the Purpose" if s["name"] == "Purpose" else "section '%s'" % s["name"], None, None, s["body"]
                continue
            yield "the text under '## Requirements'", None, None, s["intro"]
            for r in s["reqs"]:
                yield "statement", r, None, r.lead
                yield "rationale", r, None, r.rationale
                for scn in r.scenarios:
                    yield "scenario", r, scn, scn.body

    def render(self):
        out = list(self.pre)
        for s in self.sections:
            out.append(s["head"])
            if "reqs" in s:
                out += s["intro"]
                for r in s["reqs"]:
                    out += r.lines()
            else:
                out += s["body"]
        return self.bom + "".join(out).rstrip("\r\n") + self.eol


def parse_living(text):
    spec = Spec()
    if text.startswith("\ufeff"):
        spec.bom, text = "\ufeff", text[1:]
    lines = to_lines(text)
    spec.eol = eol_of(lines)
    spec.pre, parts = split_at(lines, 2)
    for i, level in enumerate(heading_levels(spec.pre)):
        if level == 1:
            spec.title_at, spec.heading = i, Heading(heading_text(spec.pre[i]), ("SPEC",))
            break
    for at, head, body in parts:
        name = heading_text(head)
        if name != "Requirements":
            spec.sections.append({"head": head, "name": name, "body": body})
            continue
        intro, items = split_at(body, 3)
        reqs = []
        for i, rhead, rbody in items:
            rat = at + 1 + i
            m = RE_REQ.match(heading_text(rhead))
            if not m:
                spec.problems.append("unexpected heading '%s' among the requirements" % rhead.strip())
                continue
            rtext, sitems = split_at(rbody, 4)
            scenarios = []
            for j, shead, sbody in sitems:
                sm = RE_SCN.match(heading_text(shead))
                if not sm or sm.group(1):
                    spec.problems.append("requirement '%s': unexpected heading '%s'" % (m.group(1), shead.strip()))
                    continue
                scenarios.append(Scenario(Heading(sm.group(2), ("SCN",)), shead, sbody, rat + 1 + j))
            reqs.append(Requirement(Heading(m.group(1), ("REQ",)), rhead, rtext, scenarios, rat))
        spec.sections.append({"head": head, "name": name, "intro": intro, "reqs": reqs})
    spec.problems += name_problems(spec, "exists more than once")
    return spec


def name_problems(spec, what):
    out = ["requirement '%s' %s" % (d, what) for d in duplicates([r.name for r in spec.reqs])]
    for r in spec.reqs:
        out += ["requirement '%s': scenario '%s' %s" % (r.name, d, what)
                for d in duplicates([s.name for s in r.scenarios])]
    return out


def references(lines):
    """Every reference in a text: (the ID, the line in the text counted from 1)."""
    return [(m, n) for n, line in enumerate(without_code(lines), 1) for m in RE_REFERENCE.findall(line)]


def list_lines(lines):
    """The lines, counted from 0, where a References list begins."""
    return [i for i, (line, fenced) in enumerate(zip(lines, fences(lines))) if not fenced and RE_LIST.match(line)]


def misplaced_list(what, lines):
    """Why a References list in this text is in the wrong place, or None. Only a statement can hold one, after it."""
    found = list_lines(lines)
    if not found:
        return None
    if what != "statement":
        return "stands in " + ("the " + what if what in ("rationale", "scenario") else what)
    if not any(not blank(l) for l in lines[:found[0]]):
        return "stands before the statement"
    if len(found) > 1:
        return "is there more than once"
    after_blank = False
    for line in lines[found[0] + 1:]:
        if blank(line):
            after_blank = True
        elif after_blank and not RE_BULLET.match(line) and not line.startswith((" ", "\t")):
            return "stands inside the statement"
    return None


# ------------------------------------------------------------- delta specification

TARGETS = {"specification": "SPEC", "Purpose": "SPEC", "requirement": "REQ", "rationale": "REQ", "scenario": "SCN"}


class Place:
    """The heading of an existing requirement below which operations stand."""

    def __init__(self, heading, at):
        self.heading, self.at = heading, at
        self.name, self.target = heading.name, heading.id


class Operation:
    def __init__(self, verb, what, heading, at, name=None, parent=None):
        self.verb, self.what, self.heading, self.at, self.parent = verb, what, heading, at, parent
        self.name = heading.name if name is None else name
        self.id = heading.id if heading.id and heading.id.startswith("DELTA-") else None
        self.creates, self.target = None, None if self.id else heading.id
        self.stated = False             # whether the metadata names the target; the heading of a place can
        self.depends = []
        self.meta_end = at + 1          # the line after the metadata
        self.before, self.before_at = None, None        # the text, and the lines it takes: (from, to)
        self.label_at = None            # the line of After or Reason
        self.text = None                # lines: After, Reason, or what is added
        self.scenarios = []             # of an added requirement: Scenario
        self.problems, self.earlier = [], None

    @property
    def introduces(self):
        """The kind of ID the operation assigns, or None."""
        return TARGETS[self.what] if self.verb == "ADDED" and self.what != "rationale" else None

    def lacks(self):
        out = [] if self.id or self.heading.damage else ["its ID"]
        if self.introduces and not self.creates:
            out.append("Creates")
        if not self.introduces and not self.stated:
            out.append("Target")
        if self.verb != "ADDED" and self.before is None:
            out.append("Before")
        return out + ["the ID of scenario '%s'" % s.name for s in self.scenarios if s.heading.lacks]

    def label(self):
        """How the operation is called in a report."""
        name = {"Purpose": "", "rationale": " of '%s'" % (self.parent.name if self.parent else "")}.get(
            self.what, " '%s'" % self.name)
        if (self.verb, self.what) in (("RENAMED", "specification"), ("REMOVED", "specification")):
            name = ""
        return "%s %s%s%s" % (self.verb, self.what, name, " [%s]" % self.id if self.id else "")


class Delta:
    def __init__(self):
        self.lines, self.bom, self.eol = [], "", "\n"
        self.heading, self.title_at = None, None
        self.new = None                 # the operation that introduces the specification
        self.purpose = None             # lines of a plain `## Purpose`
        self.ops = []                   # every operation, `new` included
        self.places = []
        self.problems = []              # what is malformed and belongs to no operation

    @property
    def target(self):
        """The specification the delta is for, by its ID."""
        return self.heading.id if self.heading and self.heading.id and self.heading.id.startswith("SPEC-") else None

    def earlier(self):
        return [(op, op.earlier) for op in self.ops if op.earlier]

    def lacking(self):
        """What completing the delta would add, in words."""
        out = []
        if not self.new and not self.target and not (self.heading and self.heading.damage):
            out.append("the title line with the ID of the specification")
        for op in self.ops:
            lacks = op.lacks()
            if lacks:
                out.append("%s: %s" % (op.label(), ", ".join(lacks)))
        return out + ["requirement '%s': the ID of the requirement" % p.name for p in self.places if p.heading.lacks]

    def malformed(self):
        return self.problems + ["%s: %s" % (op.label(), p) for op in self.ops for p in op.problems]

    def introductions(self):
        """(ID, name, kind, operation) of everything the delta introduces."""
        for op in self.ops:
            if op.creates:
                yield op.creates, op.name, op.what, op
            for s in op.scenarios:
                if s.id:
                    yield s.id, s.name, "scenario", op

    def ids(self):
        """Every ID the delta assigns, targets, refers to or depends on. Not what stands in a Before."""
        out = {i for i, _, _, _ in self.introductions()} | {self.target} | {p.target for p in self.places}
        for op in self.ops:
            out |= {op.id, op.target} | set(op.depends)
            for _, _, lines in op.texts():
                out |= {i for i, _ in references(lines)}
        return out - {None}


def _texts(self):
    """(what, ID of the element it becomes part of, lines) for each text of an operation; Before is none."""
    if self.text is None:
        return
    if self.verb == "REMOVED":
        yield "reason", None, self.text
    elif self.what == "requirement" and self.verb == "ADDED":
        lead, rationale = split_rationale(self.text)
        yield "statement", self.creates, lead
        yield "rationale", self.creates, rationale
        for s in self.scenarios:
            yield "scenario", s.id, s.body
    elif self.verb != "RENAMED":
        what = {"specification": "the Purpose", "Purpose": "the Purpose", "requirement": "statement"}.get(self.what, self.what)
        yield what, self.creates or self.target, self.text


Operation.texts = _texts


def _read_operation(d, op, start, end):
    """Metadata, Before, and After, Reason or what is added, from the lines below the heading of an operation."""
    lines, i = d.lines, start

    def skip(i):
        while i < end and blank(lines[i]):
            i += 1
        return i

    seen = set()
    while True:
        j = skip(i)
        m = RE_META.match(bare(lines[j])) if j < end else None
        if not m:
            break
        label, value = m.groups()
        if label in seen:
            op.problems.append("'**%s:**' is there more than once" % label)
        seen.add(label)
        if label == "Depends on":
            op.depends = [v.strip() for v in value.split(",") if v.strip()]
            if not op.depends:
                op.problems.append("'**Depends on:**' names no operation")
        elif (label == "Creates") != bool(op.introduces):
            op.problems.append("'**%s:**' does not belong to this operation" % label)
        elif not value:
            op.problems.append("'**%s:**' holds no ID" % label)
        elif label == "Creates":
            op.creates = value
        else:
            op.target, op.stated = value, True
        i = op.meta_end = j + 1
    i = skip(i)
    label = RE_LABEL.match(bare(lines[i])) if i < end else None
    if label and label.group(1) == "Before":
        if op.verb == "ADDED":
            op.problems.append("something that is added has no '**Before:**'")
        begin, text = i, label.group(2)
        if text:
            op.before, i = text, i + 1
        else:
            i += 1
            op.before, count = read_quote(lines[i:end])
            i += count
            if not count:
                op.problems.append("'**Before:**' is followed by no quotation")
        op.before_at = (begin, i)
        i = skip(i)
        label = RE_LABEL.match(bare(lines[i])) if i < end else None
    rest = lines[i:end]
    if op.introduces:
        op.text = rest
        if label:
            op.problems.append("what is added stands without '**%s:**'" % label.group(1))
        return
    wanted = "Reason" if op.verb == "REMOVED" else "After"
    if label and label.group(1) == wanted:
        op.label_at = i
        op.text = ([label.group(2) + "\n"] if label.group(2) else []) + lines[i + 1:end]
        if not trimmed(op.text):
            op.problems.append("'**%s:**' is empty" % wanted)
        for line, fenced in zip(op.text, fences(op.text)):
            m = None if fenced else RE_LATE_LABEL.match(line)
            if m:
                op.problems.append("'**%s:**' stands after '**%s:**'" % (m.group(1), wanted))
        return
    if not op.id and not op.heading.id:
        for n, (line, fenced) in enumerate(zip(rest, fences(rest))):
            m = None if fenced else RE_EARLIER.match(line)
            if m:
                op.earlier = ("'**%s**:'" % m.group(1), i + n + 1)
                return
        if op.verb == "MODIFIED" and op.before is None and trimmed(rest):
            op.earlier = ("text without '**After:**'", i + 1)
            return
    if label:
        op.problems.append("holds '**%s:**' where '**%s:**' is needed" % (label.group(1), wanted))
    else:
        op.problems.append("has no '**%s:**'" % wanted + (", and text that belongs to no label" if trimmed(rest) else ""))


def _check_text(op):
    """What is malformed in the text of an operation, whatever the specification holds."""
    if op.text is None or op.problems or op.earlier:
        return
    if op.verb == "RENAMED":
        lines = trimmed(op.text)
        if len(lines) != 1:
            op.problems.append("the new name is not one line")
        else:
            heading = Heading(lines[0].strip(), ())
            if heading.damage:
                op.problems.append("the new name ends with an ID or what may be one: '%s'" % heading.text)
    if op.what == "requirement" and op.verb == "MODIFIED":
        if split_rationale(op.text)[1]:
            op.problems.append("'**After:**' holds a rationale, which has operations of its own")
        elif not RE_NORMATIVE.search("".join(op.text)):
            op.problems.append("the new statement has no SHALL or MUST")
    if op.what == "rationale" and op.verb != "REMOVED" and RE_RATIONALE.match(trimmed(op.text)[0]):
        op.problems.append("'**After:**' repeats the label '**Rationale:**'")
    if op.what == "requirement" and op.verb == "ADDED":
        if not RE_NORMATIVE.search("".join(split_rationale(op.text)[0])):
            op.problems.append("has no normative statement with SHALL or MUST")
        if not op.scenarios:
            op.problems.append("has no scenario")
    if op.what == "scenario" and op.verb == "ADDED" and not trimmed(op.text):
        op.problems.append("has no steps")
    for what, _, lines in op.texts():
        reason = misplaced_list(what, lines) if what != "reason" else None
        if reason:
            op.problems.append("a '**References:**' list %s; it stands after the statement of a requirement and "
                               "before its rationale and its scenarios" % reason)


def parse_delta(text):
    """A draft or a completed delta. What completing it would add is what `lacking` says."""
    d = Delta()
    if text.startswith("\ufeff"):
        d.bom, text = "\ufeff", text[1:]
    d.lines = to_lines(text)
    d.eol = eol_of(d.lines)
    pre, parts = split_at(d.lines, 2)
    for i, level in enumerate(heading_levels(pre)):
        if level == 1:
            d.title_at, d.heading = i, Heading(heading_text(pre[i]), ("DELTA", "SPEC"))
            break
    sections_ = [(at, Heading(heading_text(head), ("DELTA",)), at + 1 + len(body), body) for at, head, body in parts]
    for dup in duplicates([h.name for _, h, _, _ in sections_]):
        d.problems.append("section '## %s' appears more than once" % dup)
    plain = [s for s in sections_ if s[1].name == "Purpose"]
    if plain:
        d.purpose = plain[0][3]

    def damaged(heading):
        if heading.damage:
            d.problems.append("'%s' holds %s" % (heading.text, heading.damage))

    if d.heading:
        damaged(d.heading)
        if not d.target and (d.purpose is not None or d.heading.id):
            op = d.new = Operation("ADDED", "specification", d.heading, d.title_at)
            _read_operation(d, op, d.title_at + 1, len(pre))
            if trimmed(op.text):
                op.problems.append("text before the first section belongs to nothing")
            op.text = d.purpose
            if op.text is None:
                op.problems.append("has no plain '## Purpose'")
            d.ops.append(op)
        elif trimmed(pre[:d.title_at] + pre[d.title_at + 1:]):
            d.problems.append("text before the first section belongs to nothing")
    elif trimmed(pre):
        d.problems.append("text before the first section belongs to nothing")

    for at, heading, end, body in sections_:
        name = heading.name
        damaged(heading)
        if name == "Purpose":
            continue
        if name in ("MODIFIED Purpose", "RENAMED Specification", "REMOVED Specification"):
            verb, what = name.split()
            op = Operation(verb, "Purpose" if what == "Purpose" else "specification", heading, at, name="")
            _read_operation(d, op, at + 1, end)
            d.ops.append(op)
            continue
        if name == "REMOVED Capability":
            op = Operation("REMOVED", "specification", heading, at, name="")
            op.earlier = ("'## REMOVED Capability'", at + 1)
            d.ops.append(op)
            continue
        verb = name[:-len(" Requirements")] if name.endswith(" Requirements") else None
        if verb not in ("ADDED", "MODIFIED", "RENAMED", "REMOVED"):
            d.problems.append("unknown section '## %s'" % name)
            continue
        intro, items = split_at(body, 3)
        if trimmed(intro):
            d.problems.append("text under '## %s' that belongs to no requirement" % name)
        for i, rhead, rbody in items:
            rat = at + 1 + i
            m = RE_REQ.match(heading_text(rhead))
            if not m:
                d.problems.append("unexpected heading '%s' in '## %s'" % (rhead.strip(), name))
                continue
            rheading = Heading(m.group(1), ("DELTA", "REQ") if verb == "MODIFIED" else ("DELTA",))
            damaged(rheading)
            direct, children = split_at(rbody, 4)
            op = Operation(verb, "requirement", rheading, rat)
            _read_operation(d, op, rat + 1, rat + 1 + len(direct))
            parent = op
            if verb == "MODIFIED" and not op.id and not trimmed(direct):
                parent = Place(rheading, rat)
                d.places.append(parent)
                if not children:
                    d.problems.append("MODIFIED requirement '%s' changes nothing" % rheading.name)
            else:
                d.ops.append(op)
            for j, shead, sbody in children:
                sat = rat + 1 + j
                send = sat + 1 + len(sbody)
                text_ = heading_text(shead)
                if verb == "ADDED":
                    sm = RE_SCN.match(text_)
                    if not sm or sm.group(1):
                        d.problems.append("added requirement '%s': unexpected heading '%s'" % (op.name, shead.strip()))
                        continue
                    sheading = Heading(sm.group(2), ("SCN",))
                    damaged(sheading)
                    op.scenarios.append(Scenario(sheading, shead, sbody, sat))
                    continue
                whole = Heading(text_, ("DELTA",))
                rm, sm = RE_RATIONALE_OP.match(whole.name), RE_SCN.match(text_)
                if verb != "MODIFIED" or not (rm or sm):
                    d.problems.append("%s requirement '%s': unexpected heading '%s'" % (verb, rheading.name, shead.strip()))
                    continue
                if rm:
                    if rm.group(2):
                        d.problems.append("requirement '%s': a rationale has no name: '%s'" % (rheading.name, shead.strip()))
                    child = Operation(rm.group(1), "rationale", whole, sat, name="", parent=parent)
                elif not sm.group(1):
                    d.problems.append("modified requirement '%s': scenario '%s' carries no operation "
                                      "(ADDED, MODIFIED, RENAMED or REMOVED)" % (rheading.name, sm.group(2)))
                    continue
                else:
                    child = Operation(sm.group(1), "scenario", Heading(sm.group(2), ("DELTA",)), sat, parent=parent)
                damaged(child.heading)
                _read_operation(d, child, sat + 1, send)
                d.ops.append(child)
    for op in d.ops:
        _check_text(op)
    if not d.ops and not d.problems:
        d.problems.append("it holds no operation")
    return d


# ------------------------------------------------------- the collection in memory

class Element:
    """An element of a specification, and where it stands."""

    def __init__(self, path, spec, req, scn, heading):
        self.path, self.spec, self.req, self.scn, self.heading = path, spec, req, scn, heading
        self.kind = "SCN" if scn else "REQ" if req else "SPEC"

    def __str__(self):
        return "%s in specs/%s" % (named(KIND[self.kind], self.heading.name, self.heading.id or self.heading.held), self.path)


class State:
    """The specifications at one point: as they are, or with changes carried out."""

    def __init__(self, specs):
        self.specs = specs          # path below specs/ -> Spec
        self._index = None

    def index(self):
        """ID -> the elements that hold it, and the same for well-formed IDs of the wrong kind."""
        if self._index is None:
            ids, wrong = {}, {}
            for path in sorted(self.specs):
                for req, scn, heading in self.specs[path].elements():
                    if heading.id or heading.held:
                        (ids if heading.id else wrong).setdefault(heading.id or heading.held, []).append(
                            Element(path, self.specs[path], req, scn, heading))
            self._index = (ids, wrong)
        return self._index

    def find(self, ident):
        return self.index()[0].get(ident, [])

    def misheld(self, ident):
        return self.index()[1].get(ident, [])


class Outcome:
    """What carrying a change out gives."""

    def __init__(self):
        self.state = None           # State with the change carried out; None when something does not fit
        self.deltas = {}            # path of the delta -> DeltaOutcome


def earlier_marks(earlier):
    return "\n".join("%s has %s in line %d" % (op.label(), mark, line) for op, (mark, line) in earlier)


class DeltaOutcome:
    def __init__(self):
        self.path = None            # where the specification stands, or will stand
        self.base, self.result = None, None
        self.problems, self.notes = [], []


def present_content(op, element):
    """What the specification holds now of what an operation changes: a text, or None where there is none."""
    spec, req, scn = element.spec, element.req, element.scn
    if op.what == "scenario":
        return "".join(scn.body) if op.verb != "RENAMED" else scn.name
    if op.what == "rationale":
        return rationale_text(req.rationale)
    if op.what == "requirement":
        return {"MODIFIED": "".join(req.lead), "RENAMED": req.name}.get(op.verb) if op.verb != "REMOVED" \
            else "".join(req.body())
    if op.verb == "RENAMED":
        return spec.title
    purpose = spec.purpose()
    return None if purpose is None else "".join(purpose)


SLOT = {("RENAMED", "specification"): "title", ("MODIFIED", "Purpose"): "Purpose", ("MODIFIED", "requirement"): "statement",
        ("RENAMED", "requirement"): "name", ("MODIFIED", "scenario"): "steps", ("RENAMED", "scenario"): "name"}


class Carrying:
    """Carries the deltas of one change out on a state, and finds every way in which they do not fit."""

    def __init__(self, project, change, deltas, base):
        self.project, self.change, self.deltas, self.base = project, change, deltas, base
        self.out = Outcome()
        self.result = State(dict(base.specs))
        self.edited, self.elements = {}, {}
        self.own = {}                       # ID -> [label] of what the change introduces
        self.unjudged = set()               # IDs of deltas that are not judged
        self.touched, self.spoken = [], set()
        self.units = [u for u in project.units() if u.partial() and u.name != change]

    def run(self):
        judged = []
        for cap, d in self.deltas:
            o = self.out.deltas[cap] = DeltaOutcome()
            earlier, lacking = d.earlier(), d.lacking()
            if earlier:
                o.problems.append(Problem("it is written in the earlier format. It is not read as if it were in the present "
                                          "one, and is not converted\n" + earlier_marks(earlier), "earlier"))
            if not earlier:
                o.problems += [Problem(p, "malformed") for p in d.malformed()]
            if lacking and not earlier:
                o.problems.insert(0, Problem("it is not completed; `assign %s` completes it. It lacks:\n%s"
                                             % (self.change, "\n".join(lacking)), "draft"))
            if lacking or earlier:
                self.unjudged |= {i for i, _, _, _ in d.introductions()}
                if d.target and self.base.find(d.target):
                    o.path = self.base.find(d.target)[0].path
                continue
            for ident, name, kind, _ in d.introductions():
                self.own.setdefault(ident, []).append("%s '%s' of changes/%s/specs/%s" % (kind, name, self.change, cap))
            judged.append((cap, d, o))
        for cap, d, o in judged:
            self.locate(cap, d, o)
        slots, removed = {}, {}
        resolved = []
        for cap, d, o in judged:
            for op in d.ops:
                element = self.resolve(d, op, o)
                if element is not None:
                    resolved.append((cap, op, o, element))
                    self.conflicts(op, element, o, slots, removed)
        for cap, op, o, element in resolved:
            for ident in (element.req and element.req.id, element.scn and element.scn.id):
                if ident in removed and removed[ident] is not op:
                    o.problems.append("%s: %s is removed and also modified, renamed or added to"
                                      % (op.label(), named("scenario" if ident.startswith("SCN") else "requirement",
                                                           (element.scn if ident.startswith("SCN") else element.req).name, ident)))
        for cap, op, o, element in resolved:
            self.compare(op, element, o)
        for cap, op, o, element in resolved:
            self.apply(op, element, o)
        for cap, d, o in judged:
            if d.new:
                self.introduce(cap, d, o)
            else:
                self.finish(d, o)
        self.result._index = None
        for cap, d, o in judged:
            self.identities(d, o)
            for op in d.ops:
                self.check_references(op, o)
            self.check_units(cap, d, o)
        self.check_removed(judged)
        if not any(o.problems for o in self.out.deltas.values()):
            self.out.state = self.result
        return self.out

    # ---- finding what an operation is for

    def missing(self, ident):
        """What is said of an ID that nothing holds; None when it is not to be reported here."""
        if ident in self.unjudged or any(ident in u.ids for u in self.units):
            return None
        wrong = self.result.misheld(ident) or self.base.misheld(ident)
        if wrong:
            return "'%s' is of the wrong kind for the element that holds it: %s" % (ident, wrong[0])
        for change, cap, op in self.project.introductions().get(ident, ()):
            if change != self.change:
                return ("'%s' is not established: %s of the pending change '%s' introduces it, and '%s' does not depend "
                        "on that change" % (ident, op.label(), change, self.change))
        return "'%s' leads to nothing: no specification holds it" % ident

    def lookup(self, ident, kinds, o, who):
        """The element of the base state with this ID; reports and returns None when there is not exactly one."""
        problem = id_problem(ident, kinds)
        if not problem:
            found = self.base.find(ident)
            if len(found) == 1:
                return found[0]
            if found:
                problem = "'%s' is held by more than one element: %s" % (ident, "; ".join(map(str, found)))
            elif ident in self.own:
                problem = "'%s' is introduced by this change itself; it is changed where it is introduced" % ident
            else:
                problem = self.missing(ident)
        if problem:
            o.problems.append(Problem("%s: %s" % (who, problem), "identity"))
        return None

    def locate(self, cap, d, o):
        if d.new:
            o.path = cap
            if cap in self.base.specs:
                there = self.base.specs[cap]
                o.problems.append(Problem("a specification stands at specs/%s already: '%s'%s. It is not overwritten"
                                          % (cap, there.title, " [%s]" % there.id if there.id else ""), "place"))
            return
        if d.purpose is not None:
            o.problems.append("a plain '## Purpose' is not allowed in a delta for an existing specification; "
                              "use '## MODIFIED Purpose'")
        element = self.lookup(d.target, ("SPEC",), o, "the specification of the delta")
        if element is None:
            return
        o.path, o.base = element.path, element.spec
        if element.path != cap:
            o.notes.append("the specification stands at specs/%s now, and the delta at the path it had before" % element.path)
        o.problems += ["living specification: " + p for p in element.spec.problems]
        spec = self.edited.get(element.path)
        if spec is None:
            spec = copy.deepcopy(element.spec)
            self.edited[element.path] = self.result.specs[element.path] = spec
            for req, scn, heading in spec.elements():
                if heading.id:
                    self.elements[heading.id] = (spec, req, scn)
        o.result = spec

    def resolve(self, d, op, o):
        """The element an operation is carried out on; for something added, what it is added to."""
        if op.problems or op is d.new or not d.new and o.base is None:
            return None
        if d.new:
            if (op.verb, op.what) != ("ADDED", "requirement"):
                o.problems.append("%s: the specification does not exist yet, so only '## ADDED Requirements' is possible"
                                  % op.label())
            return None
        if op.introduces == "REQ":
            return None
        if op.introduces == "SCN":
            ident, kind = op.parent.target, "REQ"
            if ident is None:
                return None
        else:
            ident, kind = op.target, TARGETS[op.what]
        element = self.lookup(ident, (kind,), o, op.label())
        if element is None:
            return None
        if element.spec is not o.base:
            o.problems.append(Problem("%s: the specification of the delta does not hold %s" % (op.label(), element), "identity"))
            return None
        if op.parent is not None and element.req is not None and op.parent.target not in (None, element.req.id):
            o.problems.append(Problem("%s stands below requirement '%s', and its target is %s"
                                      % (op.label(), op.parent.name, element), "identity"))
            return None
        return element

    def conflicts(self, op, element, o, slots, removed):
        ident = (element.scn or element.req or element.spec).id
        slot = "rationale" if op.what == "rationale" else SLOT.get((op.verb, op.what))
        if op.verb == "REMOVED" and slot is None:
            slot = "removal"
            removed.setdefault(ident, op)
        if op.introduces or slot is None:
            return
        first = slots.setdefault((ident, slot), op)
        if first is not op:
            o.problems.append("%s and %s alter the same content: the %s of %s" % (first.label(), op.label(), slot, element)
                              if slot != "removal" else "%s is removed more than once" % element)

    # ---- carrying out

    def compare(self, op, element, o):
        if op.introduces:
            return
        now = present_content(op, element)
        if op.verb == "ADDED":
            if now is not None:
                o.problems.append(Problem("%s: %s has a rationale already:\n%s"
                                          % (op.label(), element, "\n".join("  | " + l for l in content(now))), "stale"))
            return
        if now is None:
            o.problems.append(Problem("%s: %s has no %s; the operation expected\n%s" % (
                op.label(), element, "Purpose" if op.what in ("Purpose", "specification") else op.what,
                "\n".join("  | " + l for l in content(op.before))), "stale"))
        elif content(op.before) != content(now):
            o.problems.append(Problem("%s: what it expects of %s is not what is there now\n%s"
                                      % (op.label(), element, "\n".join(difference(op.before, now))), "stale"))

    def apply(self, op, element, o):
        ident = (element.scn or element.req or element.spec).id
        spec, req, scn = self.elements[ident]
        eol, text = spec.eol, op.text
        if op.what == "scenario" and op.verb == "ADDED":
            end_with_blank(req.scenarios[-1].body if req.scenarios else req.rationale or req.lead, eol)
            req.scenarios.append(new_scenario(op.name, op.creates, text, eol))
        elif op.what == "scenario" and op.verb == "MODIFIED":
            scn.body = block(text, eol)
        elif op.what == "scenario" and op.verb == "RENAMED":
            name = trimmed(text)[0].strip()
            scn.heading = Heading("%s [%s]" % (name, scn.id), ("SCN",))
            scn.head = "#### Scenario: %s%s" % (scn.heading.text, eol)
        elif op.what == "scenario":
            req.scenarios = [s for s in req.scenarios if s is not scn]
        elif op.what == "rationale":
            if op.verb == "ADDED":
                end_with_blank(req.lead, eol)
            req.rationale = [] if op.verb == "REMOVED" else rationale_lines("".join(text), eol)
        elif op.what == "requirement" and op.verb == "MODIFIED":
            req.lead = block(text, eol)
        elif op.what == "requirement" and op.verb == "RENAMED":
            req.heading = Heading("%s [%s]" % (trimmed(text)[0].strip(), req.id), ("REQ",))
            req.head = "### Requirement: %s%s" % (req.heading.text, eol)
        elif op.what == "requirement":
            for section in spec.sections:
                if "reqs" in section:
                    section["reqs"] = [r for r in section["reqs"] if r is not req]
            return
        elif op.what == "Purpose":
            section = spec.section("Purpose")
            if section is not None:
                section["body"] = block(text, eol)
        elif op.verb == "RENAMED":
            spec.heading = Heading("%s [%s]" % (trimmed(text)[0].strip(), spec.id), ("SPEC",))
            spec.pre[spec.title_at] = "# %s%s" % (spec.heading.text, eol)
        if req is not None and not any(req is r for _, r in self.touched):
            self.touched.append((o, req))

    def introduce(self, cap, d, o):
        requirements = [op for op in d.ops if op.what == "requirement" and op.verb == "ADDED"]
        if not requirements:
            o.problems.append("a new specification needs at least one requirement")
        if any(op.problems for op in d.ops):
            return
        o.result = parse_living(new_specification(d, requirements))
        o.problems += o.result.problems
        if cap not in self.base.specs:
            self.result.specs[cap] = o.result

    def finish(self, d, o):
        """What is added at the end of an existing specification, its removal, and what has to hold afterwards."""
        spec, base = o.result, o.base
        if spec is None:
            return
        removal = [op for op in d.ops if (op.verb, op.what) == ("REMOVED", "specification")]
        if removal:
            if any((op.verb, op.what) not in (("REMOVED", "specification"), ("REMOVED", "requirement")) for op in d.ops):
                o.problems.append("a delta that removes the specification holds no other operations")
            o.problems += ["the removal of the specification does not list %s" % named("requirement", r.name, r.id)
                           for r in spec.reqs]
            extra = [s["name"] for s in spec.sections if s["name"] not in ("Purpose", "Requirements")]
            if extra:
                o.problems.append("the specification holds content the delta does not account for: "
                                  + ", ".join("'## %s'" % e for e in extra))
            o.result = None
            self.result.specs.pop(o.path, None)
            return
        added = [op for op in d.ops if op.introduces == "REQ" and not op.problems]
        section = spec.section("Requirements")
        if added and section is None:
            if spec.sections:
                end_with_blank(spec.sections[-1]["body"], spec.eol)
            section = {"head": "## Requirements" + spec.eol, "name": "Requirements", "intro": [spec.eol], "reqs": []}
            spec.sections.append(section)
        for op in added:
            if section["reqs"]:
                last = section["reqs"][-1]
                end_with_blank(last.scenarios[-1].body if last.scenarios else last.rationale or last.lead, spec.eol)
            else:
                end_with_blank(section["intro"], spec.eol)
            section["reqs"].append(new_requirement(op, spec.eol))
        for who, req in self.touched:
            if who is o and any(req is r for r in spec.reqs):
                if not RE_NORMATIVE.search("".join(req.lead)):
                    o.problems.append("%s has no normative statement with SHALL or MUST" % named("requirement", req.name, req.id))
                if not req.scenarios:
                    o.problems.append("%s has no scenario left" % named("requirement", req.name, req.id))
        o.problems += [Problem(p, "name") for p in name_problems(spec, "would exist more than once")
                       if p.replace("would exist", "exists") not in base.problems]
        if base.reqs and not spec.reqs:
            o.problems.append("the delta removes the last requirement of the specification without '## REMOVED Specification'")

    # ---- identities and references

    def identities(self, d, o):
        for ident, name, kind, op in d.introductions():
            who = "%s '%s'" % (kind, name)
            problem = id_problem(ident, (TARGETS[kind],))
            there = self.base.find(ident) + self.base.misheld(ident)
            if problem:
                o.problems.append(Problem("%s: %s" % (op.label(), problem), "identity"))
            elif there:
                o.problems.append(Problem("%s: '%s' is assigned to the %s and is already established: %s"
                                          % (op.label(), ident, who, "; ".join(map(str, there))), "identity"))
            elif len(self.own[ident]) > 1:
                o.problems.append(Problem("'%s' is held by more than one element: %s"
                                          % (ident, "; ".join(self.own[ident])), "identity"))
        operations = self.project.operations(self.change)
        for op in d.ops:
            places = operations.get(op.id, ())
            if len(places) > 1:
                o.problems.append(Problem("'%s' is the ID of more than one operation: %s" % (op.id, _places(places)), "identity"))
            for ident in op.depends:
                problem = id_problem(ident, ("DELTA",))
                places = operations.get(ident, ())
                if not problem and len(places) > 1:
                    problem = "'%s' is the ID of more than one operation: %s" % (ident, _places(places))
                elif not problem and places and places[0][0] == self.change:
                    problem = "'%s' is an operation of the same change" % ident
                if problem:
                    o.problems.append(Problem("%s depends on %s" % (op.label(), problem), "identity"))

    def check_references(self, op, o):
        for what, element, lines in op.texts():
            states = (self.base, self.result) if what == "reason" else (self.result,)
            for ident in dict.fromkeys(i for i, _ in references(lines)):
                problem = id_problem(ident, ("SPEC", "REQ", "SCN"))
                for state in states:
                    found = state.find(ident)
                    if not problem and len(found) > 1:
                        problem = "'%s' is held by more than one element: %s" % (ident, "; ".join(map(str, found)))
                if not problem and not any(state.find(ident) for state in states):
                    problem = self.missing(ident)
                    if problem and what != "reason" and self.base.find(ident):
                        problem = "'%s' leads to nothing: the change removes %s" % (ident, self.base.find(ident)[0])
                if element:
                    self.spoken.add((ident, element))
                if problem:
                    o.problems.append(Problem("%s refers to an element in its %s: %s"
                                              % (op.label(), what.replace("the ", ""), problem), "reference"))

    def check_removed(self, judged):
        """References that stay in specs/ and lead to something the change removes."""
        gone = {i: e for i, e in self.base.index()[0].items() if not self.result.find(i)}
        if not gone:
            return
        for path in sorted(self.result.specs):
            spec = self.result.specs[path]
            for what, req, scn, lines in spec.texts():
                holder = scn or req or spec
                for ident in dict.fromkeys(i for i, _ in references(lines)):
                    if ident not in gone or (ident, holder.id) in self.spoken:
                        continue
                    o = next((o for _, _, o in judged if o.path == gone[ident][0].path), judged[0][2])
                    o.problems.append(Problem("the change removes %s, and specs/%s still refers to it: %s" % (
                        gone[ident][0], path, "%s of %s" % (what, named("scenario" if scn else "requirement", holder.name, holder.id))
                        if req else what), "reference"))

    def check_units(self, cap, d, o):
        for unit in self.units:
            used = sorted(d.ids() & unit.ids)
            if used or (d.new and cap in unit.paths()):
                o.problems.append(Problem("the migration unit staged in changes/%s/ stands in specs/ only in part, and the "
                                          "delta %s. It waits until the unit is settled" % (
                                              unit.name, "uses " + ", ".join(used) if used else
                                              "takes the place of its specification specs/" + cap), "unit"))


def _places(places):
    return "; ".join("%s in changes/%s/specs/%s" % (op.label(), change, cap) for change, cap, op in places)


def new_scenario(name, ident, text, eol):
    heading = Heading("%s [%s]" % (name, ident), ("SCN",))
    return Scenario(heading, "#### Scenario: %s%s" % (heading.text, eol), block(text, eol), None)


def new_requirement(op, eol):
    heading = Heading("%s [%s]" % (op.name, op.creates), ("REQ",))
    return Requirement(heading, "### Requirement: %s%s" % (heading.text, eol), block(op.text, eol),
                       [new_scenario(s.name, s.id, s.body, eol) for s in op.scenarios], None)


def new_specification(d, requirements):
    """The file that a delta for a new specification gives."""
    eol = d.eol
    out = ["# %s [%s]%s" % (d.new.name, d.new.creates, eol), eol, "## Purpose" + eol] + block(d.purpose, eol) \
        + ["## Requirements" + eol, eol]
    for op in requirements:
        out += new_requirement(op, eol).lines()
    return "".join(out).rstrip("\r\n") + eol


# -------------------------------------------------------------- staged migration units

class Unit:
    """What is staged in changes/.<name>.hive-migrate/, and how much of it stands in specs/."""

    def __init__(self, project, name):
        self.name = name
        self.rows = []              # (path, "stands" | "differs" | "missing" | "unclear", why or the difference)
        self.ids = set()
        for cap, d in project.deltas(name):
            self.ids |= {op.id for op in d.ops if op.id} | {i for i, _, _, _ in d.introductions()}
            path = os.path.join(project.specs, *cap.split("/"))
            exists = os.path.isfile(path)
            why = self.judge(cap, d)
            if why:
                self.rows.append((cap, "unclear", why, exists))
                continue
            if not exists:
                self.rows.append((cap, "missing", None, False))
                continue
            wanted = encode(new_specification(d, [op for op in d.ops if op is not d.new]))
            with open(path, "rb") as f:
                held = f.read()
            self.rows.append((cap, "stands", None, True) if held == wanted else
                             (cap, "differs", file_difference(wanted, held), True))

    @staticmethod
    def judge(cap, d):
        """Why it cannot be said what the delta gives, or None."""
        if d.earlier() or not d.new:
            return "the delta does not introduce a specification" if d.target or d.earlier() else "the delta is not completed"
        if d.lacking():
            return "the delta is not completed"
        if d.malformed():
            return "the delta is malformed: " + d.malformed()[0]
        requirements = [op for op in d.ops if op is not d.new]
        if any((op.verb, op.what) != ("ADDED", "requirement") for op in requirements) or not requirements:
            return "the delta does not fit as a new specification"
        problems = parse_living(new_specification(d, requirements)).problems
        return "the delta does not fit as a new specification: " + problems[0] if problems else None

    def paths(self):
        return [r[0] for r in self.rows]

    def having(self, what):
        return [r[0] for r in self.rows if r[1] == what]

    def complete(self):
        return bool(self.rows) and len(self.having("stands")) == len(self.rows)

    def partial(self):
        """A part stands in specs/, or something stands there and differs."""
        return bool(self.having("stands") or self.having("differs")) and not self.complete()

    def statement(self):
        if self.complete():
            return "all of it stands in specs/ exactly as staged: it is established, and only the cleanup is outstanding"
        if self.having("differs"):
            text = "a specification stands in specs/ and differs from what is staged: " + ", ".join(
                "specs/" + p for p in self.having("differs"))
            return text + ("; missing: " + ", ".join("specs/" + p for p in self.having("missing")) if self.having("missing") else "")
        if self.having("stands"):
            return "it is written in part: a part of it stands in specs/ exactly as staged, and the rest is missing"
        return "nothing of it stands in specs/; it can be consolidated where its deltas fit"

    def report(self, details=False):
        out = []
        for path, what, why, _ in self.rows:
            out.append("specs/%s: %s" % (path, {"stands": "stands exactly as staged", "differs": "stands there and differs",
                                                "missing": "is missing"}.get(what, "cannot be said (%s)" % why)))
            if what == "differs" and details:
                out += ["  " + l for l in why]
        return out


def file_difference(staged, held):
    """Where two files differ, for files that have to be the same byte for byte."""
    a, b = decode(staged), decode(held)
    out = []
    for text, who in ((a, "what is staged"), (b, "specs/")):
        if text.startswith("\ufeff"):
            out.append("only %s begins with a byte order mark (U+FEFF)" % who)
    a, b = a.lstrip("\ufeff"), b.lstrip("\ufeff")
    la, lb = a.split("\n"), b.split("\n")
    for x, y, who in ((la, lb, "specs/"), (lb, la, "what is staged")):
        only = [i + 1 for i, line in enumerate(y) if line.endswith("\r") and not (i < len(x) and x[i].endswith("\r"))]
        if only:
            out.append("line endings: %s has CRLF where the other has LF, first in line %d (%d line(s))" % (who, only[0], len(only)))
    a, b = a.replace("\r\n", "\n"), b.replace("\r\n", "\n")
    if content(a) != content(b):
        out += difference(a, b, "what is staged", "specs/", whole=False)
    elif a != b:
        ends = [len(t) - len(t.rstrip("\n")) for t in (a, b)]
        out.append("blank lines at the beginning or the end: what is staged ends with %d line break(s), specs/ with %d" % tuple(ends))
    return out


def decode(data):
    return data.decode("utf-8", "surrogateescape")


def encode(text):
    return text.encode("utf-8", "surrogateescape")


# -------------------------------------------------------------------- the project

class Project:
    def __init__(self, root):
        self.root = os.path.abspath(root)
        self.specs = os.path.join(self.root, "specs")
        self.changes = os.path.join(self.root, "changes")
        self.ideas = os.path.join(self.root, "ideas")
        self._cache = {}

    def once(self, key, make):
        if key not in self._cache:
            self._cache[key] = make()
        return self._cache[key]

    def read(self, path):
        """The text of an artifact, with the line endings of every system read as LF."""
        return self.read_exact(path).replace("\r\n", "\n")

    def read_exact(self, path):
        with open(path, "rb") as f:
            return decode(f.read())

    def folders(self, base):
        if not os.path.isdir(base):
            return []
        return sorted(n for n in os.listdir(base)
                      if os.path.isdir(os.path.join(base, n)) and not n.startswith("."))

    def pending(self):
        return self.once("pending", lambda: self.folders(self.changes))

    def change_dir(self, change):
        path = os.path.join(self.changes, change)
        if change in ("", ".", "..") or not os.path.isdir(path):
            raise HiveError("there is no change '%s' in changes/" % change)
        return path

    @staticmethod
    def markdown(base):
        """The Markdown files below a folder, as paths relative to it."""
        found = []
        for folder, _, files in os.walk(base):
            for name in files:
                if name.endswith(".md"):
                    found.append(os.path.relpath(os.path.join(folder, name), base).replace(os.sep, "/"))
        return sorted(found)

    def capabilities(self, change):
        """The specifications a change has a delta for, as paths below specs/."""
        return self.once(("caps", change), lambda: self.markdown(os.path.join(self.changes, change, "specs")))

    def deltas(self, change):
        return self.once(("deltas", change), lambda: [
            (cap, parse_delta(self.read_exact(os.path.join(self.changes, change, "specs", cap))))
            for cap in self.capabilities(change)])

    def living(self):
        return self.once("living", lambda: State({
            path: parse_living(self.read_exact(os.path.join(self.specs, path))) for path in self.markdown(self.specs)}))

    def without_ids(self):
        """(path, what lacks an ID) for each living specification that lacks one."""
        return [(path, spec.lacking()) for path, spec in sorted(self.living().specs.items()) if spec.lacking()]

    def units(self):
        def find():
            names = sorted(os.listdir(self.changes)) if os.path.isdir(self.changes) else []
            return [Unit(self, n) for n in names if RE_STAGED.match(n) and os.path.isdir(os.path.join(self.changes, n))]
        return self.once("units", find)

    def unit(self, name):
        return next((u for u in self.units() if u.name == name), None)

    # ---- what the changes introduce and depend on

    def operations(self, change=None):
        """DELTA ID -> [(change, delta, operation)] over the pending changes, and `change` where it is none of them."""
        def collect():
            out = {}
            for name in self.pending() + ([change] if change and change not in self.pending() else []):
                for cap, d in self.deltas(name):
                    for op in d.ops:
                        if op.id:
                            out.setdefault(op.id, []).append((name, cap, op))
            return out
        return self.once(("operations", change if change not in self.pending() else None), collect)

    def introductions(self):
        """ID -> [(change, delta, operation)] for every element a pending change introduces."""
        def collect():
            out = {}
            for name in self.pending():
                for cap, d in self.deltas(name):
                    for ident, _, _, op in d.introductions():
                        out.setdefault(ident, []).append((name, cap, op))
            return out
        return self.once("introductions", collect)

    def declared(self, change):
        path = os.path.join(self.changes, change, "idea.md")
        if not os.path.isfile(path):
            return []
        body = sections(self.read(path)).get("Depends on", [])
        return [b[2:].split(":", 1)[0].strip().strip("`") for b in bullets(body)]

    def depends_on(self, change):
        """The changes this one depends on, declared or derived from its operations. Returns (names, problems)."""
        def collect():
            names, problems = list(dict.fromkeys(self.declared(change))), []
            for name in names:
                if not os.path.isdir(os.path.join(self.changes, name)) or name.startswith("."):
                    problems.append("'%s' depends on '%s', which is not in changes/" % (change, name))
            names = [n for n in names if os.path.isdir(os.path.join(self.changes, n)) and not n.startswith(".")]
            operations = self.operations(change)
            for cap, d in self.deltas(change):
                for op in d.ops:
                    for ident in op.depends:
                        if id_problem(ident, ("DELTA",)):
                            continue            # reported where the delta is judged
                        places = operations.get(ident, [])
                        if not places:
                            problems.append("%s depends on '%s', which no pending change holds; %s"
                                            % (op.label(), ident, self.established(op)))
                        names += [c for c, _, _ in places if c != change and c not in names]
            return names, problems
        return self.once(("depends", change), collect)

    def established(self, op):
        """Whether the target of an operation is in specs/ and Before matches: facts, and no conclusion."""
        ident = op.target or (op.parent.target if op.parent is not None else None)
        if op.introduces and op.introduces != "SCN" or not ident:
            return "it introduces something and has no target to look for in specs/"
        found = self.living().find(ident)
        if len(found) != 1:
            return "its target '%s' is %s in specs/" % (ident, "more than once" if found else "not")
        if op.verb == "ADDED" or op.before is None:
            return "its target '%s' is in specs/, and it has no Before to compare" % ident
        now = present_content(op, found[0])
        return "its target '%s' is in specs/, and its Before %s what stands there" % (
            ident, "matches" if now is not None and content(now) == content(op.before) else "does not match")

    def prerequisites(self, change):
        """Every prerequisite, each after its own prerequisites. Returns (order, problems).
        With problems there is no projected state."""
        order, problems, path = [], [], []

        def visit(name):
            if name in path:
                problems.append("the dependencies form a cycle: " + " -> ".join(path[path.index(name):] + [name]))
                return
            if name in order:
                return
            path.append(name)
            names, found = self.depends_on(name)
            problems.extend(found)
            for dep in names:
                visit(dep)
            path.pop()
            order.append(name)

        visit(change)
        return order[:-1], list(dict.fromkeys(problems))

    # ---- carrying changes out

    def base(self, change, living_only=False):
        """What the deltas of a change build on. Returns (State or None, problems)."""
        def build():
            state = self.living()
            if living_only:
                return state, []
            order, problems = self.prerequisites(change)
            if problems:
                return None, ["no projected state: " + p for p in problems]
            for pre in order:
                out = Carrying(self, pre, self.deltas(pre), state).run()
                if out.state is None:
                    found = [p.split("\n")[0] for o in out.deltas.values() for p in o.problems]
                    return None, ["no projected state: the delta of prerequisite '%s' does not fit (%s)"
                                  % (pre, "; ".join(found))]
                state = out.state
            return state, []
        return self.once(("base", change, living_only), build)

    def carry_out(self, change, living_only=False):
        def build():
            base, problems = self.base(change, living_only)
            if base is not None:
                return Carrying(self, change, self.deltas(change), base).run()
            out = Outcome()
            for cap in self.capabilities(change):
                out.deltas[cap] = DeltaOutcome()
                out.deltas[cap].problems = list(problems)
            return out
        return self.once(("outcome", change, living_only), build)


def unprojected(problems):
    return all(p.startswith("no projected state") for p in problems)


def sections(text):
    _, parts = split_at(to_lines(text), 2)
    return {heading_text(h): body for _, h, body in parts}


# ---------------------------------------------------------------------- commands

def show(problem, indent="  - "):
    print(indent + problem.replace("\n", "\n" + " " * len(indent)))


def held_up(project, change):
    """While a living specification lacks an ID, nothing is done with a change that has deltas. Says so."""
    lacking = project.without_ids()
    if not lacking or not project.capabilities(change):
        return False
    print("Not done: specifications in specs/ lack IDs. Until they have them, no change to specifications is completed, "
          "judged,\nprojected or consolidated, also when it does not concern them.")
    print_lacking(lacking)
    return True


def print_lacking(lacking):
    for path, what in lacking:
        print("  specs/%s: %d without an ID" % (path, len(what)))
    print("`validate` without a change names each of them. `assign --living` adds the missing IDs, when that is asked for "
          "explicitly.")


def report_fit(change, results, against):
    failed = 0
    for cap, o in results.items():
        if o.problems:
            failed += 1
            print("specs/%s: %s" % (cap, "cannot be validated" if unprojected(o.problems) else "does not fit " + against))
            for p in o.problems:
                show(p)
        else:
            print("specs/%s: fits %s" % (cap, against))
        for note in o.notes:
            print("  note: " + note)
    return failed


def cmd_validate(project, args):
    if not args.change:
        if args.living:
            raise HiveError("--living compares the deltas of one change with the living specifications: name the change")
        return check_collection(project)
    project.change_dir(args.change)
    if not project.capabilities(args.change):
        print("%s has no delta specifications." % args.change)
        return 0
    if held_up(project, args.change):
        return 1
    unit = project.unit(args.change)
    if unit:
        for line in unit.report(details=True):
            print(line)
        print("The migration unit: %s." % unit.statement())
        if unit.complete():
            return 0
        if unit.partial():
            return 1
    results = project.carry_out(args.change, living_only=args.living).deltas
    return 1 if report_fit(args.change, results, "the living specifications" if args.living else "the projected state") else 0


def check_collection(project):
    """The living specifications and every pending change together."""
    living, found = project.living(), []

    def fault(path, text):
        found.append(path)
        show("%s: %s" % (path, text), "")

    lacking = project.without_ids()
    for path, spec in sorted(living.specs.items()):
        here = "specs/" + path
        missing = spec.lacking()
        if missing:
            fault(here, "is in the earlier format or incomplete: %d without an ID\n%s" % (
                len(missing), "\n".join("  " + m for m in missing)))
        for p in spec.problems:
            fault(here, p)
        for req, scn, heading in spec.elements():
            if heading.damage:
                fault(here, "the heading of %s holds %s: '%s'. Nothing is put in its place" % (
                    named(KIND["SCN" if scn else "REQ" if req else "SPEC"], heading.name, None), heading.damage, heading.text))
    ids, wrong = living.index()
    for ident, places in sorted(ids.items()):
        if len(places) > 1:
            fault("specs/", "'%s' is held by more than one element: %s" % (ident, "; ".join(map(str, places))))
    introduced = project.introductions()
    for path, spec in sorted(living.specs.items()):
        for what, req, scn, lines in spec.texts():
            where = "%s of %s" % (what, named("scenario" if scn else "requirement", (scn or req).name, (scn or req).id)) if req else what
            reason = misplaced_list(what, lines)
            if reason:
                fault("specs/" + path, "%s: a '**References:**' list %s; it stands after the statement of a requirement and "
                                       "before its rationale and its scenarios. Nothing is moved" % (where, reason))
            for ident in dict.fromkeys(i for i, _ in references(lines)):
                problem = id_problem(ident, ("SPEC", "REQ", "SCN"))
                if not problem and ident in wrong and ident not in ids:
                    problem = "'%s' is of the wrong kind for the element that holds it: %s" % (ident, wrong[ident][0])
                if not problem and ident not in ids:
                    problem = "'%s' leads to nothing" % ident + "".join(
                        "; %s of the pending change '%s' introduces it" % (op.label(), change)
                        for change, _, op in introduced.get(ident, ()))
                if problem:
                    fault("specs/" + path, "%s refers to an element: %s" % (where, problem))
    for ident, places in sorted(introduced.items()):
        for change, cap, op in places:
            judged = None if lacking else project.carry_out(change).deltas.get(cap)
            told = judged and any(getattr(p, "kind", None) == "identity" and "'%s'" % ident in p for p in judged.problems)
            if ident in ids and not told:
                fault("changes/%s/specs/%s" % (change, cap), "%s introduces '%s', which is already established: %s"
                      % (op.label(), ident, "; ".join(map(str, ids[ident]))))
        if len(places) > 1:
            fault("changes/", "'%s' is introduced more than once: %s" % (ident, _places(places)))
    for unit in project.units():
        if unit.partial():
            fault("changes/%s/" % unit.name, "the staged migration unit stands in specs/ only in part: %s\n%s"
                  % (unit.statement(), "\n".join("  " + l for l in unit.report())))
    waiting = []
    for change in project.pending():
        for cap, d in project.deltas(change):
            if lacking and d.earlier():
                fault("changes/%s/specs/%s" % (change, cap), "it is written in the earlier format\n" + earlier_marks(d.earlier()))
        if lacking and project.capabilities(change):
            waiting.append(change)
            continue
        results = project.carry_out(change).deltas
        for p in project.prerequisites(change)[1] if not results else ():
            fault("changes/" + change, p)
        for cap, o in results.items():
            for p in o.problems:
                fault("changes/%s/specs/%s" % (change, cap), p)
    if waiting:
        print("Waiting until every specification in specs/ has its IDs, and neither fitting nor not fitting: " + ", ".join(waiting))
    if found:
        print("%d fault(s) in %d place(s). No file was changed." % (len(found), len(set(found))))
        return 1
    print("No fault found in %d specification(s) and %d pending change(s)." % (len(living.specs), len(project.pending())))
    return 0


def cmd_project(project, args):
    project.change_dir(args.change)
    if held_up(project, args.change):
        return 1
    results = project.carry_out(args.change).deltas
    if args.capability and args.capability not in results:
        raise HiveError("%s has no delta for specs/%s" % (args.change, args.capability))
    status = 0
    for cap in [args.capability] if args.capability else sorted(results):
        o = results[cap]
        print("===== specs/%s (%s) =====" % (o.path or cap, "before the change" if args.base else "with the change carried out"))
        if o.problems:
            status = 1
            print("no projected state:")
            for p in o.problems:
                show(p)
        elif args.base:
            print(o.base.render() if o.base else "(the specification does not exist yet)\n", end="")
        elif o.result is None:
            print("(the specification is removed)")
        else:
            print(o.result.render(), end="")
    return status


def cmd_consolidate(project, args):
    project.change_dir(args.change)
    if held_up(project, args.change):
        return 1
    unit = project.unit(args.change)
    if unit and unit.complete():
        print("Nothing remains to be consolidated: every specification of the unit stands in specs/ exactly as staged.")
        return 0
    if unit and unit.having("differs"):
        print("Not consolidated: %s. Nothing was changed." % unit.statement())
        for line in unit.report(details=True):
            print("  " + line)
        return 1
    deps = list(dict.fromkeys(project.declared(args.change) + project.depends_on(args.change)[0] + [
        ident for _, d in project.deltas(args.change) for op in d.ops for ident in op.depends
        if ident not in project.operations(args.change)]))
    if deps:
        print("Not consolidated: %s still depends on %s. Prerequisites are consolidated first, and the entry that names "
              "them is removed." % (args.change, ", ".join(deps)))
        return 1
    if not project.capabilities(args.change):
        print("%s has no delta specifications; the living specifications stay as they are." % args.change)
        return 0
    standing = unit.having("stands") if unit else []
    if standing:        # the unit is judged as a whole, on the specifications without the part of it that stands
        rest = State({p: s for p, s in project.living().specs.items() if p not in standing})
        results = Carrying(project, args.change, project.deltas(args.change), rest).run().deltas
    else:
        results = project.carry_out(args.change, living_only=True).deltas
    if any(o.problems for o in results.values()):
        print("Not consolidated: a delta does not fit the living specifications. Nothing was changed.")
        for cap, o in results.items():
            for p in o.problems:
                show("specs/%s: %s" % (cap, p))
        return 1
    plan = {}       # path -> (new text or None for deletion, what)
    for cap, o in results.items():
        if cap not in standing:
            plan[o.path] = (o.result.render() if o.result else None,
                            "deleted" if o.result is None else "created" if o.base is None else "changed")
        for note in o.notes:
            print("note: specs/%s: %s" % (cap, note))
    if args.dry_run:
        for path, (_, what) in sorted(plan.items()):
            print("would be %s: specs/%s" % (what, path))
        return 0
    if not write(project.specs, plan, "Not consolidated"):
        return 1
    for path, (_, what) in sorted(plan.items()):
        print("%s: specs/%s" % (what, path))
    if standing:
        print("Untouched, because they stood there exactly as staged: " + ", ".join("specs/" + p for p in standing))
    if unit:
        print("The migration unit is written completely.")
    print("The change folder and the other changes were not touched.")
    return 0


def write(base, plan, failed, prune=None):
    """Write the files of a plan below a folder, all or none. Says why when it fails."""
    try:
        write_files([(os.path.join(base, *path.split("/")), None if text is None else encode(text))
                     for path, (text, _) in sorted(plan.items())], prune=prune)
        return True
    except WriteFailed as error:
        print("%s: %s." % (failed, error))
        return False


def cmd_withdraw(project, args):
    project.change_dir(args.unit)
    unit = project.unit(args.unit)
    refused = "Not withdrawn: %s. Nothing was changed."
    if not unit:
        print(refused % ("'%s' is not the staging directory of a migration unit (changes/.<name>.hive-migrate/)" % args.unit))
        return 1
    unclear = [r for r in unit.rows if r[1] == "unclear"]
    if not unit.rows:
        print(refused % "nothing is staged there")
    elif unclear:
        print(refused % "; ".join("specs/%s: %s" % (r[0], r[2]) for r in unclear))
    elif unit.having("differs") or not unit.partial():
        print(refused % (unit.statement() if not unit.complete() else
                         "all of the unit stands in specs/; a migration that was written is not taken back"))
        for line in unit.report(details=True) if unit.having("differs") else ():
            print("  " + line)
    else:
        plan = {path: (None, "removed") for path in unit.having("stands")}
        if not write(project.specs, plan, "Not withdrawn", prune=project.specs):
            return 1
        for path in sorted(plan):
            print("removed: specs/%s" % path)
        print("What is staged in changes/%s/, the log of the migration and every other file were not touched." % unit.name)
        return 0
    return 1


# ---------------------------------------------------------- completing deltas

class Edits:
    """Lines added to a file and headings that get an ID. Nothing else in the file changes."""

    def __init__(self, lines, eol):
        self.lines, self.eol = list(lines), eol
        self.inserted, self.replaced = {}, {}

    def insert(self, at, lines):
        self.inserted.setdefault(at, []).extend(lines)

    def blank_at(self, at):
        return at >= len(self.lines) or blank(self.lines[at])

    def text(self):
        out = []
        for i in range(len(self.lines) + 1):
            new = with_eol(self.inserted.get(i, []), self.eol)
            if new and out and not out[-1].endswith("\n"):
                out[-1] += self.eol
            out += new
            if i < len(self.lines):
                out.append(self.replaced.get(i, self.lines[i]))
        return "".join(out)

    def __bool__(self):
        return bool(self.inserted or self.replaced)


class Completing:
    """Completes the deltas of one change. Guesses nothing: what cannot be assigned is a problem."""

    def __init__(self, project, change, base):
        self.project, self.change, self.base, self.ids = project, change, base, Ids(project)
        self.problems, self.done = [], []

    def problem(self, cap, line, text):
        self.problems.append("changes/%s/specs/%s%s: %s" % (
            self.change, cap, "" if line is None else ", line %d" % (line + 1), text))

    def by_name(self, cap, op, candidates, kind, where):
        """The one element with the name of the heading, or None with a problem."""
        found = [c for c in candidates if op.heading.name in (c.heading.name, c.heading.text)]
        what = "%s '%s'" % (kind, op.heading.name)
        if len(found) == 1:
            if found[0].heading.id:
                return found[0]
            self.problem(cap, op.at, "%s holds %s in %s; nothing is put in its place" % (what, found[0].heading.damage, where))
        elif found:
            self.problem(cap, op.at, "%s could mean more than one element of %s" % (what, where))
        else:
            hint = ""
            for change in self.project.pending():
                for ocap, d in self.project.deltas(change):
                    for ident, name, k, other in d.introductions():
                        if name == op.heading.name and k == kind:
                            hint = "; this change introduces one of that name itself, in changes/%s/specs/%s" % (change, ocap) \
                                if change == self.change else "; %s of the pending change '%s' introduces one of that name, " \
                                "and '%s' does not depend on that change" % (other.label(), change, self.change)
            self.problem(cap, op.at, "%s is not in %s%s" % (what, where, hint))
        return None

    def single(self, cap, op, ident, kind):
        problem = id_problem(ident, (kind,))
        found = self.base.find(ident)
        if not problem and len(found) != 1:
            problem = "'%s' is held by more than one element: %s" % (ident, "; ".join(map(str, found))) if found \
                else "no specification the change builds on holds '%s'" % ident
        if problem:
            self.problem(cap, op.at, problem)
            return None
        return found[0]

    def delta(self, cap, d):
        """The completed text of a delta, or None when nothing is lacking."""
        there = self.base.specs.get(cap)
        if d.earlier():
            self.problem(cap, None, "the delta is written in the earlier format and changes something that exists. It is not "
                                    "completed, and no Before is made for it\n" + earlier_marks(d.earlier()))
            return None
        for p in d.malformed():
            self.problem(cap, None, p)
        edits = Edits(d.lines, d.eol)
        spec = None
        if d.target:
            element = self.single(cap, Place(d.heading, d.title_at), d.target, "SPEC")
            spec = element and element.spec
        elif not d.new or not d.new.id:
            if there is not None and d.purpose is not None:
                self.problem(cap, d.title_at, "a specification stands at specs/%s already ('%s'). A new one needs another "
                             "path, and a delta for an existing one has no plain '## Purpose'" % (cap, there.title))
                return None
            if there is None and not d.new:
                self.problem(cap, None, "there is no specification at specs/%s in what the change builds on, and a new one needs "
                                     "a title '# <Title>' and a plain '## Purpose'" % cap)
                return None
            if there is not None:
                spec = there
                if not there.id:
                    self.problem(cap, None, "the title of specs/%s holds %s" % (cap, there.heading.damage))
                elif d.heading is None:
                    edits.insert(0, ["# %s [%s]\n" % (there.title, there.id), "\n"])
                elif d.heading.name != there.title:
                    self.problem(cap, d.title_at, "the title '%s' is not that of specs/%s, '%s'; a new title is given under "
                                                  "'## RENAMED Specification'" % (d.heading.name, cap, there.title))
                elif d.heading.lacks:
                    edits.replaced[d.title_at] = add_id(d.lines[d.title_at], there.id)
        requirements = {}
        for place in d.places:
            requirements[id(place)] = self.requirement(cap, place, spec, d)
            element = requirements[id(place)]
            if element and place.heading.lacks:
                edits.replaced[place.at] = add_id(d.lines[place.at], element.req.id)
        for op in d.ops:
            self.operation(cap, d, op, spec, requirements, edits)
        return d.bom + edits.text() if edits else None

    def requirement(self, cap, op, spec, d):
        if op.target:
            return self.single(cap, op, op.target, "REQ")
        if spec is None:
            if d.new:
                self.problem(cap, op.at, "requirement '%s': the specification does not exist yet, so only '## ADDED "
                                         "Requirements' is possible" % op.name)
            return None
        path = next((p for p, s in self.base.specs.items() if s is spec), cap)
        found = self.by_name(cap, op, spec.reqs, "requirement", "specs/" + path)
        return self.single(cap, op, found.id, "REQ") if found else None

    def operation(self, cap, d, op, spec, requirements, edits):
        lacks = op.lacks()
        if not lacks or op.problems:
            if op.what == "requirement" and op.verb != "ADDED":
                requirements[id(op)] = self.requirement(cap, op, spec, d)
            return
        element, filled = None, []
        if op.introduces:
            pass                        # nothing to look for: a parent that is missing was reported at its heading
        elif op.what in ("specification", "Purpose"):
            if spec is not None:
                element = self.single(cap, op, op.target or spec.id, "SPEC")
            elif d.new:
                self.problem(cap, op.at, "%s: the specification does not exist yet" % op.label())
        elif op.what == "requirement":
            element = requirements[id(op)] = self.requirement(cap, op, spec, d)
        else:
            parent = requirements.get(id(op.parent))
            if op.what == "rationale":
                element = self.single(cap, op, op.target, "REQ") if op.target else parent
            elif op.target:
                element = self.single(cap, op, op.target, "SCN")
            elif parent:
                found = self.by_name(cap, op, parent.req.scenarios, "scenario", "requirement '%s'" % parent.req.name)
                element = self.single(cap, op, found.id, "SCN") if found else None
        if not op.introduces and element is None:
            return                      # reported where it was looked for
        ident = op.id or self.ids.new("DELTA")
        if not op.id:
            line = d.lines[op.at]
            edits.replaced[op.at] = line.replace("[%s]" % op.heading.id, "[%s]" % ident) if op.heading.id else add_id(line, ident)
        top, body_at = [], op.meta_end
        if op.introduces and not op.creates:
            op_id = self.ids.new(op.introduces)
            top, filled = ["**Creates:** %s\n" % op_id], ["introduces " + op_id]
        elif not op.introduces and not op.stated:
            target = (element.scn if op.what == "scenario" else element.req if op.what in ("requirement", "rationale")
                      else element.spec).id
            top, filled = ["**Target:** %s\n" % target], ["target " + target]
        edits.insert(op.at + 1, top)
        if op.verb != "ADDED" and op.before is None:
            now = present_content(op, element)
            if now is None:
                self.problem(cap, op.at, "%s: %s has none" % (op.label(), element))
                return
            before = write_before(now)
            if not blank(edits.lines[op.label_at - 1]):
                before = ["\n"] + before
            edits.insert(op.label_at, before + ["\n"])
            filled.append("Before from %s" % element)
        elif top and not edits.blank_at(body_at):
            edits.insert(body_at, ["\n"])
        for s in op.scenarios:
            if s.heading.lacks:
                scn = self.ids.new("SCN")
                edits.replaced[s.at] = add_id(d.lines[s.at], scn)
                filled.append("scenario '%s' %s" % (s.name, scn))
        self.done.append((cap, "%s: %s" % (op.label() + ("" if op.id else " [%s]" % ident), ", ".join(filled) or "its ID")))


BLOCKING = ("malformed", "identity", "place", "name", "earlier", "draft")


def cmd_assign(project, args):
    if args.living:
        if args.change or args.renew:
            raise HiveError("--living adds the missing IDs to specs/ and nothing else; it takes no change")
        return assign_living(project)
    if not args.change:
        raise HiveError("name the change whose deltas are to be completed, or give --living")
    folder = project.change_dir(args.change)
    if not project.capabilities(args.change):
        print("%s has no delta specifications." % args.change)
        return 0
    if held_up(project, args.change):
        return 1
    base, problems = project.base(args.change)
    if args.renew:
        return renew(project, args.change, args.renew, base, problems)
    work = Completing(project, args.change, base) if base else None
    plan = {}
    for cap, d in project.deltas(args.change) if base else ():
        text = work.delta(cap, d)
        if text is not None:
            plan[cap] = (text, "completed")
    problems = problems + (work.problems if work else [])
    after = {}
    if not problems:        # judge the result before anything is written
        completed = [(cap, parse_delta(plan[cap][0]) if cap in plan else d) for cap, d in project.deltas(args.change)]
        after = Carrying(project, args.change, completed, base).run().deltas
        problems = ["changes/%s/specs/%s: %s" % (args.change, cap, p) for cap, o in after.items() for p in o.problems
                    if getattr(p, "kind", "") in BLOCKING] if plan else []
    if problems:
        print("Not completed: no file was changed. %d problem(s):" % len(problems))
        for p in problems:
            show(p)
        return 1
    if plan and not write(os.path.join(folder, "specs"), plan, "Not completed"):
        return 1
    for cap in sorted(plan):
        print("completed: changes/%s/specs/%s" % (args.change, cap))
        for where, what in work.done:
            if where == cap:
                print("  " + what)
    if not plan:
        print("Every delta of %s is complete already. No file was changed." % args.change)
    left = [(cap, p) for cap, o in after.items() for p in o.problems]
    if left:
        print("\nThe deltas are complete and do not fit yet:")
        for cap, p in left:
            show("specs/%s: %s" % (cap, p))
        return 1
    return 0


def renew(project, change, ident, base, problems):
    """Give one operation the present content as Before, and show both."""
    if base is None:
        print("Not renewed: no file was changed.")
        for p in problems:
            show(p)
        return 1
    found = [(cap, d, op) for cap, d in project.deltas(change) for op in d.ops if op.id == ident]
    if len(found) != 1:
        raise HiveError("%s operation of '%s' has the ID '%s'" % ("more than one" if found else "no", change, ident))
    cap, d, op = found[0]
    element = None
    if op.before is None or not op.target:
        reason = "%s has no Before that could be renewed" % op.label()
    else:
        reason = id_problem(op.target, (TARGETS[op.what],))
        places = base.find(op.target)
        if not reason and len(places) != 1:
            reason = "its target '%s' is held by %s" % (op.target, "more than one element" if places else "nothing the change builds on")
        element = None if reason else places[0]
    now = present_content(op, element) if element else None
    if element and now is None:
        reason = "%s has nothing there any more" % element
    if reason:
        print("Not renewed: %s. No file was changed." % reason)
        return 1
    if content(op.before) == content(now):
        print("%s: Before is what the specification holds now. No file was changed." % op.label())
        return 0
    start, end = op.before_at
    lines = d.lines[:start] + with_eol(write_before(now), d.eol) + d.lines[end:]
    if not write(os.path.join(project.changes, change, "specs"), {cap: (d.bom + "".join(lines), "renewed")}, "Not renewed"):
        return 1
    print("renewed: %s in changes/%s/specs/%s" % (op.label(), change, cap))
    for line in difference(op.before, now, "Before until now", "Before from now on"):
        print("  " + line)
    print("What the operation wants was not changed. Whether it still holds is to be decided.")
    return 0


def assign_living(project):
    """Add the missing IDs to the headings in specs/, and nothing else."""
    ids, plan, report, faults = Ids(project), {}, {}, []
    for path, spec in sorted(project.living().specs.items()):
        text = project.read_exact(os.path.join(project.specs, path))
        bom = "\ufeff" if text.startswith("\ufeff") else ""
        lines = to_lines(text[len(bom):])
        if not spec.heading:
            faults.append("specs/%s: it has no title '# <Title>', so it cannot be identified" % path)
        faults += ["specs/%s: %s" % (path, p) for p in spec.problems]
        for req, scn, heading in spec.elements():
            kind = "SCN" if scn else "REQ" if req else "SPEC"
            if heading.damage:
                faults.append("specs/%s: the heading of %s holds %s: '%s'. It was left as it is" % (
                    path, named(KIND[kind], heading.name, None), heading.damage, heading.text))
            if not heading.lacks:
                continue
            at = scn.at if scn else req.at if req else spec.title_at
            ident = ids.new(kind)
            lines[at] = add_id(lines[at], ident)
            report.setdefault(path, []).append("%s %s" % (named(KIND[kind], heading.name, None), ident))
        if path in report:
            plan[path] = (bom + "".join(lines), "changed")
    if plan and not write(project.specs, plan, "No ID was added"):
        return 1
    for path in sorted(report):
        print("specs/" + path)
        for line in report[path]:
            print("  " + line)
    print("%d ID(s) added in %d file(s)." % (sum(map(len, report.values())), len(report)))
    for f in faults:
        show(f)
    return 1 if faults else 0


# ---------------------------------------------------------- status and relations

def open_questions(body):
    """State of an `Open Questions` section: absent, empty, none, or the number of questions."""
    if body is None:
        return "absent"
    content_ = [l for l in body if l.strip()]
    if not content_:
        return "empty"
    if len(content_) == 1 and content_[0].strip() == "None":
        return "none"
    return len(bullets(body)) or len(content_)


def read_tasks(body):
    tasks, current = [], None
    for line in body:
        m = RE_TASK.match(line)
        if m:
            current = {"text": m.group(2).strip(), "ticked": m.group(1) != " ",
                       "verify": False, "evidence": False, "reopened": None}
            tasks.append(current)
        elif current and line.startswith((" ", "\t")):
            item = line.strip()
            if item.startswith("- Verify:"):
                current["verify"] = True
            elif item.startswith("- Evidence:"):
                current["evidence"] = True
            elif item.startswith("- Reopened:"):
                current["reopened"] = item[len("- Reopened:"):].strip()
    return tasks


def altered(project, cap, d):
    """ID -> name of every existing element a delta changes, renames or removes. A draft is looked up by name."""
    out = {}
    spec = project.living().specs.get(cap)

    def requirement(op):
        found = spec.requirement(op.name) if spec and not op.target else None
        return op.target or (found.id if found else None)

    for op in d.ops:
        if op.introduces:
            continue
        if op.what in ("specification", "Purpose"):
            ident, name = op.target or d.target or (spec.id if spec else None), "the %s" % (
                "Purpose" if op.what == "Purpose" else "title" if op.verb == "RENAMED" else "whole specification")
        elif op.what == "scenario":
            req = spec.requirement(op.parent.name) if spec and not op.target else None
            found = req.scenario(op.name) if req else None
            ident = op.target or (found.id if found else None)
            name = named("scenario", op.name, ident)
        else:
            ident = requirement(op.parent if op.what == "rationale" else op)
            name = named("requirement", (op.parent if op.what == "rationale" else op).name, ident)
        if ident:
            out.setdefault(ident, name)
    return out


def subject(project, cap, d):
    """What tells that two deltas are for the same specification: its ID, or the path while there is none."""
    living = project.living().specs.get(cap)
    return d.target or (living.id if living and living.id and not d.new else None) or cap


def describe(project, base, name, pending, waiting):
    folder = os.path.join(base, name)
    info = {"name": name, "files": {}, "logs": sorted(f for f in os.listdir(folder) if f.endswith(".log.md"))}
    for filename in ("idea.md", "design.md", "tasks.md"):
        path = os.path.join(folder, filename)
        if not os.path.isfile(path):
            continue
        secs = sections(project.read(path))
        entry = {"open_questions": open_questions(secs.get("Open Questions")),
                 "findings": len(bullets(secs.get("Findings", [])))}
        if filename == "idea.md":
            verification = secs.get("Verification")
            if verification is not None:
                entry["verification"] = {
                    "entries": len(bullets(verification)),
                    "reopened": [b.strip()[2:] for b in bullets(verification) if b.startswith("- Reopened:")]}
        if filename == "tasks.md":
            tasks = read_tasks(secs.get("Tasks", []))
            entry["tasks"] = {
                "total": len(tasks),
                "ticked": sum(1 for t in tasks if t["ticked"]),
                "without_verify": [t["text"] for t in tasks if not t["verify"]],
                "ticked_without_evidence": [t["text"] for t in tasks if t["ticked"] and not t["evidence"]],
                "reopened": [t["text"] for t in tasks if t["reopened"] is not None]}
        info["files"][filename] = entry
    if pending is None:
        return info

    declared = project.declared(name)
    info["depends_on"] = declared + [n for n in project.depends_on(name)[0] if n not in declared]
    info["needed_by"] = [c for c in pending if name in project.depends_on(c)[0]]
    info["dependency_problems"] = project.prerequisites(name)[1]
    info["deltas"] = {}
    results = {} if waiting else project.carry_out(name).deltas
    for cap, d in project.deltas(name):
        own, also = altered(project, cap, d), {}
        for other in pending:
            for ocap, od in project.deltas(other) if other != name else ():
                if subject(project, ocap, od) == subject(project, cap, d):
                    theirs = altered(project, ocap, od)
                    also.setdefault(other, []).extend(own[i] for i in own if i in theirs)
        info["deltas"][cap] = {
            "problems": None if waiting else list(results[cap].problems),
            "notes": [] if waiting else results[cap].notes,
            "also_changed_by": list(also),
            "same_elements": {other: names for other, names in also.items() if names}}
    return info


def print_change(info, is_change):
    print(info["name"])
    for filename, entry in info["files"].items():
        oq = entry["open_questions"]
        text = {"absent": "no Open Questions section", "empty": "Open Questions is empty",
                "none": "Open Questions: None"}.get(oq, "%s open question(s)" % oq)
        parts = [text]
        if entry["findings"]:
            parts.append("%d finding(s)" % entry["findings"])
        if "tasks" in entry:
            t = entry["tasks"]
            parts.append("%d of %d tasks ticked" % (t["ticked"], t["total"]))
            if t["reopened"]:
                parts.append("%d reopened" % len(t["reopened"]))
            if t["without_verify"]:
                parts.append("%d without a Verify line" % len(t["without_verify"]))
            if t["ticked_without_evidence"]:
                parts.append("%d ticked without an Evidence line" % len(t["ticked_without_evidence"]))
        if "verification" in entry:
            v = entry["verification"]
            parts.append("Verification: %d entr%s, %d reopened"
                         % (v["entries"], "y" if v["entries"] == 1 else "ies", len(v["reopened"])))
        print("  %-10s %s" % (filename, "; ".join(parts)))
    if not is_change:
        if info["logs"]:
            print("  logs       " + ", ".join(info["logs"]))
        return
    for filename in ("design.md", "tasks.md"):
        if filename not in info["files"]:
            print("  %-10s not there (not yet, or not needed)" % filename)
    for cap, d in info["deltas"].items():
        state = "waits: specifications in specs/ lack IDs" if d["problems"] is None else "fits" if not d["problems"] else \
            "cannot be validated" if unprojected(d["problems"]) else "does not fit"
        line = "  delta      specs/%s: %s" % (cap, state)
        if d["also_changed_by"]:
            line += "; also changed by " + ", ".join(d["also_changed_by"])
        print(line)
        for other, names in d["same_elements"].items():
            print("               %s alters the same: %s" % (other, ", ".join(names)))
        for note in d["notes"]:
            print("               note: " + note)
        for p in d["problems"] or ():
            show(p, "               - ")
    if not info["deltas"]:
        print("  delta      none")
    if info["depends_on"]:
        print("  depends on " + ", ".join(info["depends_on"]))
    if info["needed_by"]:
        print("  needed by  " + ", ".join(info["needed_by"]))
    for p in info["dependency_problems"]:
        print("  problem    " + p)
    if info["logs"]:
        print("  logs       " + ", ".join(info["logs"]))


def cmd_status(project, args):
    pending = project.pending()
    lacking = project.without_ids()
    if args.change:
        project.change_dir(args.change)
        report = {"changes": [describe(project, project.changes, args.change, pending, bool(lacking))]}
    else:
        report = {
            "ideas": [describe(project, project.ideas, n, None, False) for n in project.folders(project.ideas)],
            "changes": [describe(project, project.changes, n, pending, bool(lacking)) for n in pending],
            "activities_without_folder": sorted(
                f for f in (os.listdir(project.changes) if os.path.isdir(project.changes) else [])
                if f.endswith(".log.md") and os.path.isfile(os.path.join(project.changes, f)))}
    units = [u for u in project.units() if u.partial()]
    if lacking:
        report["specifications_without_ids"] = {path: what for path, what in lacking}
    if units:
        report["migration_units_in_part"] = [
            {"directory": "changes/%s/" % u.name, "state": u.statement(),
             "specifications": {row[0]: row[1] for row in u.rows}} for u in units]
    if args.json:
        print(json.dumps(report, indent=2))
        return 0
    if report.get("ideas"):
        print("IDEAS")
        for info in report["ideas"]:
            print_change(info, False)
        print()
    if report["changes"]:
        print("CHANGES")
        for info in report["changes"]:
            print_change(info, True)
    elif not report.get("ideas"):
        print("There are no ideas and no changes.")
    if report.get("activities_without_folder"):
        print("\nUNFINISHED ACTIVITIES WITHOUT A FOLDER")
        for f in report["activities_without_folder"]:
            print("  changes/" + f)
    if units:
        print("\nMIGRATION UNITS THAT STAND IN specs/ ONLY IN PART")
        for u in units:
            print("  changes/%s/: %s" % (u.name, u.statement()))
            for line in u.report():
                print("    " + line)
        print("  A change that uses one of these waits; every other change goes on.")
    if lacking:
        print("\nSPECIFICATIONS WITHOUT IDS")
        print("Whether a delta fits is not said while they lack them, and no change to specifications can be finished.")
        print_lacking(lacking)
    print("\nThese are facts read from the files. Whether a change is ready for an activity is not judged here.")
    return 0


def touched(d):
    """What a delta adds, changes, renames or removes: [(kind, name)], each once, and the IDs that go with it."""
    names, ids = [], []
    for op in d.ops:
        kind = "scenario" if op.what == "scenario" else "requirement"
        if op.parent is not None:
            names.append(("requirement", op.parent.name))
            ids.append(op.parent.target)
        if op.what in ("requirement", "scenario"):
            names.append((kind, op.name))
            if op.verb == "RENAMED" and op.text and trimmed(op.text):
                names.append((kind, trimmed(op.text)[0].strip()))
        names += [("scenario", s.name) for s in op.scenarios]
        ids += [op.id, op.creates, op.target] + [s.id for s in op.scenarios]
    return list(dict.fromkeys(names)), [i for i in dict.fromkeys(ids) if i]


def shortened(line):
    line = line.strip()
    return line if len(line) <= 110 else line[:107] + "..."


def cmd_related(project, args):
    """Candidates for the look at other pending changes. Reports places to read, judges no effect."""
    change = args.change
    if not change and not args.term:
        raise HiveError("name a change or an ID, or give at least one --term")
    if change and RE_PREFIX.match(change) and not os.path.isdir(os.path.join(project.changes, change)):
        return list_references(project, change)
    subjects, own = [], {}                       # (label, text searched for); specification -> requirement names
    if change:
        project.change_dir(change)
        for cap, d in project.deltas(change):
            names, ids = touched(d)
            own[subject(project, cap, d)] = [n for kind, n in names if kind == "requirement"]
            subjects.append(("specification %s" % cap, cap))
            if d.target:
                subjects.append(("ID %s" % d.target, d.target))
            subjects += [("%s '%s'" % (kind, n), n) for kind, n in sorted(names, key=lambda x: x[0])]
            subjects += [("ID %s" % i, i) for i in ids]
    subjects += [("term '%s'" % term, term) for term in args.term if term.strip()]
    subjects = list(dict.fromkeys(subjects))

    print("Searched for:")
    for label, _ in subjects:
        print("  " + label)
    if change and not own and not args.term:
        print("  nothing: %s has no delta specifications. Name what it alters with --term." % change)

    related, unrelated = [], []
    for other in project.pending():
        if other == change:
            continue
        lines = []
        if change and change in project.depends_on(other)[0]:
            lines.append("depends on %s" % change)
        if change and other in project.depends_on(change)[0]:
            lines.append("is a prerequisite of %s" % change)
        base = os.path.join(project.changes, other)
        same = set()
        for cap, d in project.deltas(other):
            key = subject(project, cap, d)
            if key in own:
                same.add("specs/" + cap)
                both = [n for kind, n in touched(d)[0] if kind == "requirement" and n in own[key]]
                lines.append("specs/%s: a delta for the same specification%s" % (
                    cap, "; both change " + ", ".join("requirement '%s'" % n for n in both) if both else ""))
        files = [n for n in ("idea.md", "design.md", "tasks.md") if os.path.isfile(os.path.join(base, n))]
        for name in files + ["specs/" + cap for cap in project.capabilities(other)]:
            for number, line in enumerate(to_lines(project.read(os.path.join(base, name))), 1):
                low = line.lower()
                hits = [label for label, text in subjects
                        if text.lower() in low and (name not in same or label.startswith(("term ", "ID DELTA-")))]
                if hits:
                    lines.append("%s:%d  %s  | %s" % (name, number, "; ".join(hits), shortened(line)))
        (related if lines else unrelated).append((other, lines))

    print("\nNAMED IN")
    for other, lines in related:
        print(other)
        for line in lines:
            print("  " + line)
    if not related:
        print("  no other change")
    if unrelated:
        print("\nNOT NAMED IN\n  " + ", ".join(name for name, _ in unrelated))
    print("\nThese are places to read, not effects. A match is text that was found, also inside a Before, and shows neither "
          "a reference\nnor a dependency. A change that relies on the altered behavior without naming it is not found: "
          "search again with its words (--term).")
    return 0


def list_references(project, ident):
    """What an element refers to, and every place in specs/ and the pending changes that refers to it."""
    problem = id_problem(ident, tuple(KIND))
    if problem:
        raise HiveError(problem)
    living = project.living()
    places, to, frm = [str(e) for e in living.find(ident) + living.misheld(ident)], [], []
    for path, spec in sorted(living.specs.items()):
        for what, req, scn, lines in spec.texts():
            where = "specs/%s: %s" % (path, "%s of %s" % (what, named("scenario" if scn else "requirement", (scn or req).name,
                                                                      (scn or req).id)) if req else what)
            holders = {spec.id, req and req.id, scn and scn.id}
            for found, _ in references(lines):
                if found == ident:
                    to.append(where)
                if ident in holders:
                    frm.append((found, where))
    for change in project.pending():
        for cap, d in project.deltas(change):
            here = "changes/%s/specs/%s" % (change, cap)
            places += ["%s '%s' [%s], introduced by %s in %s" % (kind, name, ident, op.label(), here)
                       for i, name, kind, op in d.introductions() if i == ident]
            for op in d.ops:
                if op.id == ident:
                    places.append("operation %s in %s" % (op.label(), here))
                    frm += [(i, "%s: Depends on" % here) for i in op.depends]
                if ident in op.depends:
                    to.append("%s: %s depends on it" % (here, op.label()))
                for what, element, lines in op.texts():
                    where = "%s: %s of %s" % (here, what, op.label())
                    parents = {element, op.creates, op.id, op.target, op.parent and op.parent.target, d.target}
                    for found, _ in references(lines):
                        if found == ident:
                            to.append(where)
                        if ident in parents and what != "reason" or ident == op.id:
                            frm.append((found, where))
    print("\n".join(places) if places else "No specification and no pending change holds '%s'." % ident)
    print("\nREFERRED TO IN")
    for line in dict.fromkeys(to):
        print("  " + line)
    if not to:
        print("  nothing")
    print("\nREFERS TO")
    for found, where in dict.fromkeys(frm):
        held = living.find(found)
        print("  %s  (%s)" % (held[0] if held else "'%s', which no living specification holds" % found, where))
    if not frm:
        print("  nothing")
    texts = []
    for base, folders in ((project.changes, project.pending()), (project.ideas, project.folders(project.ideas))):
        for name in folders:
            for filename in ("idea.md", "design.md", "tasks.md"):
                path = os.path.join(base, name, filename)
                if os.path.isfile(path):
                    texts += ["%s/%s/%s:%d  | %s" % (os.path.basename(base), name, filename, n, shortened(line))
                              for n, line in enumerate(to_lines(project.read(path)), 1) if ident in line]
    if texts:
        print("\nNAMED IN OTHER FILES (text, not checked)")
        for line in texts:
            print("  " + line)
    return 0 if places else 1


def main(argv=None):
    parser = argparse.ArgumentParser(prog="hive.py", description="Hive specification tooling")
    parser.add_argument("--root", default=".", help="root of the project (default: the current directory)")
    sub = parser.add_subparsers(dest="command")
    sub.required = True

    p = sub.add_parser("status", help="facts read from ideas/ and changes/")
    p.add_argument("change", nargs="?")
    p.add_argument("--json", action="store_true")
    p.set_defaults(run=cmd_status)

    p = sub.add_parser("assign", help="complete the deltas of a change: IDs, targets and starting points")
    p.add_argument("change", nargs="?")
    p.add_argument("--renew", metavar="DELTA-ID", help="give this one operation the present content as Before")
    p.add_argument("--living", action="store_true", help="add the missing IDs to the living specifications instead")
    p.set_defaults(run=cmd_assign)

    p = sub.add_parser("validate", help="check that each delta of a change fits; without a change, the whole collection")
    p.add_argument("change", nargs="?")
    p.add_argument("--living", action="store_true",
                   help="against the living specifications only, as at consolidation")
    p.set_defaults(run=cmd_validate)

    p = sub.add_parser("project", help="print the specifications with the change carried out")
    p.add_argument("change")
    p.add_argument("capability", nargs="?", metavar="specification", help="path of its delta, for example clubs/lifecycle.md")
    p.add_argument("--base", action="store_true", help="print what the delta is validated against instead")
    p.set_defaults(run=cmd_project)

    p = sub.add_parser("consolidate", help="carry the deltas of a change out on the living specifications")
    p.add_argument("change")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(run=cmd_consolidate)

    p = sub.add_parser("related", help="places in the other changes that name what a change alters, or the references of an ID")
    p.add_argument("change", nargs="?", metavar="change|ID")
    p.add_argument("--term", action="append", default=[],
                   help="further text to search for: a word of the domain, a state, a file of the code; repeatable")
    p.set_defaults(run=cmd_related)

    p = sub.add_parser("withdraw", help="remove from specs/ the written part of a migration unit that was interrupted")
    p.add_argument("unit", help="the staging directory, .<name>.hive-migrate")
    p.set_defaults(run=cmd_withdraw)

    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")       # a byte that is not UTF-8 is shown, not a crash
    try:
        return args.run(Project(args.root), args)
    except HiveError as error:
        print("error: %s" % error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
