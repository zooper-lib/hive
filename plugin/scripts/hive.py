#!/usr/bin/env python3
"""Hive specification tooling.

Deterministic operations on a project's Hive artifacts:

  status [change]            facts read from ideas/ and changes/; changes nothing
  assign <change>            complete the deltas of a change: IDs, targets, starting points
  assign --living            add the missing IDs to the living specifications
  validate [change]          does each delta fit? Without a change: the whole collection
  overview [change]          every specification with its title and its Purpose; with --names, the names of the
                             requirements of selected ones
  project <change> [spec]    the specifications as they stand with the change carried out
  consolidate <change>       carry the deltas out on the living specifications; with --keep and --put-back,
                             put them back when the closing fails that the consolidation belongs to
  related [change|ID]        places that name what a change alters, or what refers to an element
  withdraw <staged unit>     remove the written part of an interrupted migration unit
  upgrade                    what is in an earlier format; with --prepare and --write, its conversion

The format is defined in docs/specification-format.md, which stays the authority.
Run from the root of the project, or pass --root. Needs Python 3.8+, nothing else.

The tool reports facts and carries out operations. It does not judge whether a
change is ready, complete or correct. Only `assign`, and `upgrade` where it is told to write, change a change folder.
"""

import argparse
import collections
import copy
import difflib
import hashlib
import json
import os
import re
import secrets
import shutil
import signal
import sys
import tempfile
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
RE_INLINE_CODE = re.compile(r"(?<![`\\])(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.S)
RE_ID_BEHIND = re.compile(r"\s*\[(?:SPEC|REQ|SCN|DELTA)-[^\[\]\n]*\]")
RE_ADDED_ID = re.compile(r" \[((?:SPEC|REQ|SCN)-%s)\]" % BODY)
RE_LINK_TO_HEADING = re.compile(r"\]\(([^)#\s]+\.md)#[^)\s]+\)")
RE_STAGED = re.compile(r"^\..+\.hive-migrate$")
KIND = {"SPEC": "specification", "REQ": "requirement", "SCN": "scenario", "DELTA": "operation"}


class HiveError(Exception):
    """A problem that stops the command, as opposed to a finding it reports."""


class Problem(str):
    """A finding, with the kind of problem it is where a command has to tell them apart.

    `bears` names the specifications, by their paths below specs/, whose text or whose references the problem can alter
    in what carrying a change out gives. It is stated only where that is established, and is None where it is not known.
    """

    def __new__(cls, text, kind="", bears=None):
        self = super().__new__(cls, text)
        self.kind, self.bears = kind, bears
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


def inline_code(lines):
    """The lines with code blocks emptied, and the inline code in them: its text, and the (line, column) where it
    begins and where it ends, both counted from 0, its backticks included."""
    out, spans = [bare(l) for l in lines], []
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
                text = "\n".join(out[start:i])
                for m in RE_INLINE_CODE.finditer(text):
                    ends = [(start + text.count("\n", 0, at), at - text.rfind("\n", 0, at) - 1) for at in m.span()]
                    spans.append((m.group(2), ends[0], ends[1]))
            start = i
    return out, spans


def without_code(lines):
    """The lines with everything in code blocks and inline code replaced by spaces."""
    out, spans = inline_code(lines)
    for _, (first, begin), (last, end) in spans:
        for i in range(first, last + 1):
            a, b = begin if i == first else 0, end if i == last else len(out[i])
            out[i] = out[i][:a] + " " * (b - a) + out[i][b:]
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
        self.found = None                                     # every line of it in the file it was read from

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
        self.sections = []          # dicts: head, name, at (the line below the heading), body | (intro, reqs)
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
        """(what, requirement or None, scenario or None, lines, line of the file where they begin) for every text
        outside the headings. The line, counted from 0, is that of the file as it was read, and None for new text."""
        yield "the text before the first section", None, None, \
            [l if i != self.title_at else "\n" for i, l in enumerate(self.pre)], 0
        for s in self.sections:
            at = s["at"]
            if "reqs" not in s:
                yield "the Purpose" if s["name"] == "Purpose" else "section '%s'" % s["name"], None, None, s["body"], at
                continue
            yield "the text under '## Requirements'", None, None, s["intro"], at
            for r in s["reqs"]:
                at = None if r.at is None else r.at + 1
                yield "statement", r, None, r.lead, at
                yield "rationale", r, None, r.rationale, None if at is None else at + len(r.lead)
                for scn in r.scenarios:
                    yield "scenario", r, scn, scn.body, None if scn.at is None else scn.at + 1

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
            spec.sections.append({"head": head, "name": name, "at": at + 1, "body": body})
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
            reqs[-1].found = [rhead] + rbody
        spec.sections.append({"head": head, "name": name, "at": at + 1, "intro": intro, "reqs": reqs})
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
        self.text_at = None             # the line of the delta where they begin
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
            for _, _, lines, _ in op.texts():
                out |= {i for i, _ in references(lines)}
        return out - {None}


def _texts(self):
    """(what, ID of the element it becomes part of, lines, line of the delta where they begin) for each text of an
    operation; Before is none. The first line can be the end of the line of its label."""
    if self.text is None:
        return
    if self.verb == "REMOVED":
        yield "reason", None, self.text, self.text_at
    elif self.what == "requirement" and self.verb == "ADDED":
        lead, rationale = split_rationale(self.text)
        yield "statement", self.creates, lead, self.text_at
        yield "rationale", self.creates, rationale, self.text_at + len(lead)
        for s in self.scenarios:
            yield "scenario", s.id, s.body, s.at + 1
    elif self.verb != "RENAMED":
        what = {"specification": "the Purpose", "Purpose": "the Purpose", "requirement": "statement"}.get(self.what, self.what)
        yield what, self.creates or self.target, self.text, self.text_at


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
        op.text, op.text_at = rest, i
        if label:
            op.problems.append("what is added stands without '**%s:**'" % label.group(1))
        return
    wanted = "Reason" if op.verb == "REMOVED" else "After"
    if label and label.group(1) == wanted:
        op.label_at = i
        op.text = ([label.group(2) + "\n"] if label.group(2) else []) + lines[i + 1:end]
        op.text_at = i if label.group(2) else i + 1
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
    if op.what == "scenario" and op.verb == "ADDED" and not trimmed(op.text):
        op.problems.append("has no steps")
    for what, _, lines, _ in op.texts():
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
            op.text, op.text_at = d.purpose, plain[0][0] + 1 if plain else None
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


# ------------------------------------------------------- the kinds of intent

COLLECTIONS = ("product", "technical")
OUTSIDE = "outside specs/product/ and specs/technical/"


def collection_of(path):
    """The collection a path below specs/ lies in, in the project or in a change, which says the kind of intent; None
    outside both. Only the first part of the path counts."""
    first, _, rest = path.partition("/")
    return first if rest and first in COLLECTIONS else None


def wrong_direction(path, places):
    """Why the specification at `path` may not refer to an element that stands at these places, or None."""
    if collection_of(path) == "product":
        for place in places:
            if collection_of(place.path) == "technical":
                return ("%s: a product specification does not refer to a technical one. A reference across the kinds leads only "
                        "from a technical specification to a product specification" % place)
    return None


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

    def product_established(self):
        """Whether every problem is known to leave the product specifications of the result as they are: their text, and
        what their references lead to. Every operation on them was then carried out, since one that was not is a problem
        too. This makes the result no state that anything may be built on."""
        return all(getattr(p, "bears", None) is not None and all(collection_of(path) == "technical" for path in p.bears)
                   for o in self.deltas.values() for p in o.problems)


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
                                          "one, and is not converted. " + REDEFINE + "\n" + earlier_marks(earlier), "earlier"))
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
                    o.problems.append(Problem("%s: %s is removed and also modified, renamed or added to"
                                              % (op.label(), named("scenario" if ident.startswith("SCN") else "requirement",
                                                                   (element.scn if ident.startswith("SCN") else element.req).name, ident)),
                                              bears=(element.path,)))
        for cap, op, o, element in resolved:
            self.compare(op, element, o)
        for cap, op, o, element in resolved:
            self.apply(op, element, o)
        for cap, d, o in judged:
            before = len(o.problems)
            if d.new:
                self.introduce(cap, d, o)
            else:
                self.finish(d, o)
            # What these two find lies in the resulting specification itself.
            o.problems[before:] = [Problem(p, getattr(p, "kind", ""), (o.path,)) for p in o.problems[before:]]
        self.result._index = None
        for cap, d, o in judged:
            self.identities(d, o)
            for op in d.ops:
                self.check_references(cap, op, o)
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

    def nowhere(self, ident):
        """Whether no specification holds this ID and no pending change introduces it, so that nothing can stand there."""
        return not (self.base.find(ident) or self.base.misheld(ident) or self.result.misheld(ident)
                    or ident in self.own or ident in self.project.introductions())

    def lookup(self, ident, kinds, o, who, bears=None):
        """The element of the base state with this ID; reports and returns None when there is not exactly one. `bears`:
        what it bears on when the ID stands nowhere."""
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
            o.problems.append(Problem("%s: %s" % (who, problem), "identity",
                                      bears if self.nowhere(ident) and not id_problem(ident, kinds) else None))
        return None

    def check_kind(self, cap, element, o):
        """The delta and the specification it targets (None for a new one) each stand in a collection, the same one."""
        own, there = collection_of(cap), element and collection_of(element.path)
        delta = "changes/%s/specs/%s" % (self.change, cap)
        if own is None:
            o.problems.append(Problem("the delta stands %s, at %s, so nothing says which kind of intent it states. "
                                      "Nothing is moved" % (OUTSIDE, delta), "kind"))
        if element and there is None:
            o.problems.append(Problem("its specification stands at specs/%s, %s: it is one without a kind. Nothing is moved"
                                      % (element.path, OUTSIDE), "kind"))
        if own and there and own != there:
            o.problems.append(Problem("the delta and its specification disagree on the kind: %s says %s intent, and specs/%s "
                                      "says %s intent. Neither is taken from the other, and nothing is moved: which one holds "
                                      "is for the user to settle" % (delta, own, element.path, there), "kind"))

    def locate(self, cap, d, o):
        if d.new:
            self.check_kind(cap, None, o)
            o.path = cap
            if cap in self.base.specs:
                there = self.base.specs[cap]
                o.problems.append(Problem("a specification stands at specs/%s already: '%s'%s. It is not overwritten"
                                          % (cap, there.title, " [%s]" % there.id if there.id else ""), "place", (cap,)))
            return
        if d.purpose is not None:
            o.problems.append("a plain '## Purpose' is not allowed in a delta for an existing specification; "
                              "use '## MODIFIED Purpose'")
        element = self.lookup(d.target, ("SPEC",), o, "the specification of the delta")
        if element is None:
            return
        o.path, o.base = element.path, element.spec
        self.check_kind(cap, element, o)
        if element.path != cap and collection_of(element.path) == collection_of(cap):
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
        # An operation whose target stands nowhere could only have altered its own specification, unless it stands below
        # a requirement of another one.
        place = op.parent and op.parent.target
        confined = not place or place == ident or all(e.spec is o.base for e in self.base.find(place))
        element = self.lookup(ident, (kind,), o, op.label(), (o.path,) if confined else None)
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
            o.problems.append(Problem("%s and %s alter the same content: the %s of %s" % (first.label(), op.label(), slot, element)
                                      if slot != "removal" else "%s is removed more than once" % element, bears=(element.path,)))

    # ---- carrying out

    def compare(self, op, element, o):
        if op.introduces:
            return
        now = present_content(op, element)
        if op.verb == "ADDED":
            if now is not None:
                o.problems.append(Problem("%s: %s has a rationale already:\n%s"
                                          % (op.label(), element, "\n".join("  | " + l for l in content(now))), "stale", (element.path,)))
            return
        if now is None:
            o.problems.append(Problem("%s: %s has no %s; the operation expected\n%s" % (
                op.label(), element, "Purpose" if op.what in ("Purpose", "specification") else op.what,
                "\n".join("  | " + l for l in content(op.before))), "stale", (element.path,)))
        elif content(op.before) != content(now):
            o.problems.append(Problem("%s: what it expects of %s is not what is there now\n%s"
                                      % (op.label(), element, "\n".join(difference(op.before, now))), "stale",
                                      (element.path,)))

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
            section = {"head": "## Requirements" + spec.eol, "name": "Requirements", "at": None, "intro": [spec.eol],
                       "reqs": []}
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

    def check_references(self, cap, op, o):
        for what, element, lines, _ in op.texts():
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
                    # The reason of a removal becomes part of no specification.
                    o.problems.append(Problem("%s refers to an element in its %s: %s"
                                              % (op.label(), what.replace("the ", ""), problem), "reference",
                                              () if what == "reason" else (o.path or cap,)))
                elif what != "reason":
                    problem = wrong_direction(o.path or cap, self.result.find(ident))
                    if problem:
                        o.problems.append(Problem("%s refers to an element in its %s: %s"
                                                  % (op.label(), what.replace("the ", ""), problem), "kind"))

    def check_removed(self, judged):
        """References that stay in specs/ and lead to something the change removes."""
        gone = {i: e for i, e in self.base.index()[0].items() if not self.result.find(i)}
        if not gone:
            return
        for path in sorted(self.result.specs):
            spec = self.result.specs[path]
            for what, req, scn, lines, _ in spec.texts():
                holder = scn or req or spec
                for ident in dict.fromkeys(i for i, _ in references(lines)):
                    if ident not in gone or (ident, holder.id) in self.spoken:
                        continue
                    o = next((o for _, _, o in judged if o.path == gone[ident][0].path), judged[0][2])
                    o.problems.append(Problem("the change removes %s, and specs/%s still refers to it: %s" % (
                        gone[ident][0], path, "%s of %s" % (what, named("scenario" if scn else "requirement", holder.name, holder.id))
                        if req else what), "reference", (path,)))

    def check_units(self, cap, d, o):
        for unit in self.units:
            used = sorted(d.ids() & unit.ids)
            if used or (d.new and cap in unit.paths()):
                o.problems.append(Problem("the migration unit staged in changes/%s/ stands in specs/ only in part, and the "
                                          "delta %s. It waits until the unit is settled" % (
                                              unit.name, "uses " + ", ".join(used) if used else
                                              "takes the place of its specification specs/" + cap), "unit"))
            elif d.target in unit.purposes and any(op.what == "Purpose" for op in d.ops):
                o.problems.append(Problem("the migration unit staged in changes/%s/ stands in specs/ only in part, and the "
                                          "delta changes the Purpose of its specification specs/%s, which the unit changes too. "
                                          "It waits until the unit is settled" % (unit.name, o.path or cap), "unit"))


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
        self.purposes = set()       # IDs of the existing specifications whose Purpose it changes
        self.additions = {}         # path of a delta that adds to an existing specification -> (path of that one, delta)
        for cap, d in project.deltas(name):
            self.ids |= {op.id for op in d.ops if op.id} | {i for i, _, _, _ in d.introductions()}
            self.purposes |= {d.target for op in d.ops if op.what == "Purpose" and d.target}
            path = os.path.join(project.specs, *cap.split("/"))
            exists = os.path.isfile(path)
            to = project.living().find(d.target) if self.adds(d) else None
            why = self.judge(cap, d, to)
            if why:
                self.rows.append((cap, "unclear", why, exists))
                continue
            if to:
                self.additions[cap] = (to[0].path, d)
                self.rows.append((cap,) + self.compare(d, to[0].spec) + (True,))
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
    def adds(d):
        """Whether the delta adds requirements to an existing specification and at most changes its Purpose."""
        what = [(op.verb, op.what) for op in d.ops]
        return bool(d.target) and ("ADDED", "requirement") in what and \
            set(what) <= {("ADDED", "requirement"), ("MODIFIED", "Purpose")}

    @staticmethod
    def judge(cap, d, to):
        """Why it cannot be said what the delta gives, or None. `to`: what holds the ID of the specification it adds to."""
        if d.earlier() or not d.new and to is None:
            return "the delta does not introduce a specification, nor does it only add requirements to an existing one" \
                if d.target or d.earlier() else "the delta is not completed"
        if d.lacking():
            return "the delta is not completed"
        if d.malformed():
            return "the delta is malformed: " + d.malformed()[0]
        if to is not None:
            return None if len(to) == 1 else "the delta does not fit: %s holds '%s', the one it adds to" % (
                "more than one element" if to else "no specification", d.target)
        requirements = [op for op in d.ops if op is not d.new]
        if any((op.verb, op.what) != ("ADDED", "requirement") for op in requirements) or not requirements:
            return "the delta does not fit as a new specification"
        problems = parse_living(new_specification(d, requirements)).problems
        return "the delta does not fit as a new specification: " + problems[0] if problems else None

    @staticmethod
    def compare(d, spec):
        """How much of what the delta adds the specification holds as consolidating writes it, and what is said of each
        part. Nothing else of the specification counts, nor do the blank lines around a part."""
        exact, held_at_all, said = [], False, []
        for op in d.ops:
            if op.what == "Purpose":
                who, wanted, held = "the Purpose", block(op.text, spec.eol), spec.purpose() or []
            else:
                who, wanted = named("requirement", op.name, op.creates), new_requirement(op, spec.eol).lines()
                held = [line for r in spec.reqs if r.id == op.creates for line in r.found]
                held_at_all = held_at_all or bool(held)
            wanted, held = "".join(trimmed(wanted)), "".join(trimmed(held))
            exact.append(wanted == held)
            if exact[-1]:
                said.append(who + " stands exactly")
            elif not held:
                said.append(who + " is not there")
            else:
                said.append(who + (" is not the one the delta gives" if op.what == "Purpose" else " differs")
                            + ", counting from its first line:")
                said += ["  " + line for line in file_difference(encode(wanted), encode(held))]
        return ("stands", None) if all(exact) else ("differs", said) if held_at_all or any(exact) else ("missing", None)

    def without(self, project, cap):
        """The specification without what a delta of the unit added to it, taken out with the operations every change uses,
        and the text of that file. Everything else stays as it is, the blank lines around a part and at the end included."""
        path, d = self.additions[cap]
        carrying, back, o = Carrying(project, self.name, [], project.living()), Delta(), DeltaOutcome()
        back.heading = d.heading
        carrying.locate(cap, back, o)
        here = {h.id: Element(path, o.base, req, scn, h) for req, scn, h in o.base.elements()}
        for op in d.ops:
            purpose = op.what == "Purpose"
            undo = Operation("MODIFIED" if purpose else "REMOVED", op.what, op.heading, op.at)
            undo.text = to_lines(op.before) if purpose else None
            carrying.apply(undo, here[d.target if purpose else op.creates], o)
            if purpose:
                held, section = o.base.purpose(), o.result.section("Purpose")
                first = next(i for i, line in enumerate(held) if not blank(line))
                section["body"] = held[:first] + trimmed(section["body"]) + held[first + len(trimmed(held)):]
        text, held = o.result.render(), project.read_exact(os.path.join(project.specs, *path.split("/")))
        last = o.base.sections[-1].get("reqs")
        if not last or last[-1].id not in {op.creates for op in d.ops}:
            text = text.rstrip("\r\n") + held[len(held.rstrip("\r\n")):]
        return o.result, text

    def paths(self):
        return [r[0] for r in self.rows]

    def where(self, path):
        """Where the specification of a staged delta stands or will stand."""
        return self.additions[path][0] if path in self.additions else path

    def having(self, what):
        return [r[0] for r in self.rows if r[1] == what]

    def complete(self):
        return bool(self.rows) and len(self.having("stands")) == len(self.rows)

    def partial(self):
        """A part stands in specs/, or something stands there and differs."""
        return bool(self.having("stands") or self.having("differs")) and not self.complete()

    def statement(self):
        def places(what):
            return ", ".join("specs/" + self.where(p) for p in self.having(what))
        unclear = "; it cannot be said of " + places("unclear") if self.having("unclear") else ""
        missing = "; missing: " + places("missing") if self.having("missing") else ""
        if self.complete():
            return "all of it stands in specs/ exactly as staged: it is established, and only the cleanup is outstanding"
        if self.having("differs"):
            return "a specification stands in specs/ and differs from what is staged: " + places("differs") + missing + unclear
        if self.having("stands"):
            return "it is written in part: a part of it stands in specs/ exactly as staged" + (
                missing + unclear if unclear else ", and the rest is missing")
        return "nothing of it %sstands in specs/; it can be consolidated where its deltas fit%s" % (
            "that can be judged " if unclear else "", unclear)

    def report(self, details=False):
        out = []
        for path, what, why, _ in self.rows:
            adds = "what the unit adds to it " if path in self.additions else ""
            out.append("specs/%s: %s%s" % (self.where(path), adds, {
                "stands": "stands exactly as staged", "differs": "stands there and differs",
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
    def __init__(self, root, texts=None):
        self.root = os.path.abspath(root)
        self.texts = texts or {}        # path below the root -> the text that stands in place of the file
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
        text = self.texts.get(os.path.relpath(path, self.root).replace(os.sep, "/")) if self.texts else None
        if text is not None:
            return text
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

    def staged_at(self, file):
        """The staged migration unit that a file of specs/ belongs to, or None. While the unit is staged, a conversion
        leaves the file alone."""
        return next((u for u in self.units() if file.startswith("specs/") and file[len("specs/"):] in u.paths()), None)

    def gets_no_ids(self, path):
        """Why a conversion gives the headings of a living specification no IDs, or None."""
        unit = self.staged_at("specs/" + path)
        if unit:
            return "it has no ID, and gets none while its specification belongs to the migration unit staged in changes/%s/" % unit.name
        spec = self.living().specs.get(path)
        return None if spec and spec.heading else "it has no ID, and its specification has no title and gets none"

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


# ------------------------------------------------- references written before elements had IDs

class Meant:
    """An element that a title or a path can mean. `why` says why no ID can be put there for it, or is None."""

    def __init__(self, path, kind, name, ident, why, above=None, at=None):
        self.path, self.kind, self.name, self.id, self.why = path, kind, name, ident, why
        self.above = above          # of a scenario: the name of its requirement
        self.at = at                # the line of its heading in specs/, where it stands there

    def same(self, other):
        return (self.path, self.kind, self.name, self.above, self.at) == (other.path, other.kind, other.name, other.above, other.at)

    def __str__(self):
        return "%s%s in specs/%s" % (named(KIND[self.kind], self.name, self.id),
                                     " of '%s'" % self.above if self.above else "", self.path)


class Against:
    """What a title or a path in a text can mean: in the living specifications, or in a pending change."""

    def __init__(self, project, change=None):
        self.project, self.change = project, change
        self.added, self.unsettled = {}, {}         # path -> [Meant]; path -> why nothing there is resolved
        self.states = self.of_reason = [project.living()]
        if change is None:
            return
        base, carried = project.base(change)[0], project.carry_out(change).state
        if carried:
            self.states, self.of_reason = [carried], [base, carried]
            return
        self.states = self.of_reason = [base or project.living()]
        for cap, d in project.deltas(change):
            path = self.place(cap, d)
            if base is None:
                self.unsettled[path] = "there is no state that the change '%s' starts from" % change
            elif d.earlier() or d.problems:
                self.unsettled[path] = "the change '%s' cannot be carried out, and its delta for specs/%s cannot be read" % (change, path)
            elif any(op.verb in ("RENAMED", "REMOVED") for op in d.ops):
                self.unsettled[path] = ("the change '%s' cannot be carried out, and it renames or removes something in specs/%s"
                                        % (change, path))
            self.added.setdefault(path, []).extend(self.introduced(path, d))
        self.stateless = "there is no state that the change '%s' starts from" % change if base is None else None

    stateless = None

    def place(self, cap, d):
        """The path of the specification a delta is for."""
        found = self.states[0].find(d.target) if d.target else ()
        return found[0].path if len(found) == 1 else cap

    @staticmethod
    def introduced(path, d):
        def meant(kind, name, ident, above=None):
            why = None if ident and not id_problem(ident, (kind,)) else "its ID is not valid" if ident else \
                "the draft that adds it is not completed, so it has no ID"
            return Meant(path, kind, name, ident, why, above)
        for op in () if d.earlier() else d.ops:
            if op.introduces:
                yield meant(op.introduces, op.name, op.creates, op.parent.name if op.parent is not None else None)
                for s in op.scenarios:
                    yield meant("SCN", s.name, s.id, op.name)

    def elements(self, path, reason=False):
        """Every element of the specification at a path, or None when there is no specification."""
        out, there = {}, False
        for state in self.of_reason if reason else self.states:
            spec = state.specs.get(path)
            there = there or spec is not None
            for req, scn, heading in spec.elements() if spec else ():
                at = scn.at if scn else req.at if req else spec.title_at
                why = self.unsettled.get(path) or self.stateless
                if heading.id and len(state.find(heading.id)) > 1:
                    why = why or "its ID is held by more than one element"
                elif heading.damage:
                    why = why or "its ID is damaged"
                elif not heading.id:
                    why = why or self.project.gets_no_ids(path)
                out.setdefault((heading.id, heading.name, at), Meant(path, "SCN" if scn else "REQ" if req else "SPEC", heading.name, heading.id,
                                                       why, req.name if scn else None, at))
        added = self.added.get(path, [])
        for m in added:
            m.why = self.unsettled.get(path) or self.stateless or m.why
        return list(out.values()) + added if there or added else None


class Mention:
    """Inline code that holds a title or a path: a reference by title and path, or a place that may be a reference."""

    def __init__(self, file, at, column, text, kind, line, meant, path=None):
        self.file, self.at, self.column = file, at, column      # where an ID is put: the line and the column, from 0
        self.text, self.kind, self.line, self.meant = text, kind, line, meant
        self.path = path                # of a reference: the path of the specification, below specs/

    @property
    def key(self):
        return "%s:%d:%d" % (self.file, self.at + 1, self.column + 1)

    @property
    def why(self):
        """Why the reference is not resolved, or None."""
        return self.meant[0].why if len(self.meant) == 1 else "%d requirements or scenarios of specs/%s have this title" % (
            len(self.meant), self.path)

    @property
    def target(self):
        return None if self.why else self.meant[0]

    def __str__(self):
        return "line %d: `%s` " % (self.at + 1, self.text) + (
            "with the path specs/%s: its target cannot be resolved: %s" % (self.path, self.why) if self.why else "means %s" % self.target)


def every_text(project):
    """(file, what the text is read against, path of its own specification, what it is, lines, line where they begin,
    lines of the file or None) for the living specifications and what the pending deltas in the present format add or rewrite."""
    against = Against(project)
    for path, spec in sorted(project.living().specs.items()):
        for what, _, _, lines, at in spec.texts():
            yield "specs/" + path, against, path, what, lines, at, None
    for change in project.pending():
        against = Against(project, change) if project.capabilities(change) else None
        for cap, d in project.deltas(change):
            for op in () if d.earlier() else d.ops:
                for what, _, lines, at in op.texts():
                    yield "changes/%s/specs/%s" % (change, cap), against, against.place(cap, d), what, lines, at, d.lines


def earlier_references(project):
    """(references by title and path, places that may be references) as lists of Mention, in the order of the files."""
    def find():
        references_, places = [], []
        for file, against, own, what, lines, at, whole in every_text(project):
            if not any("`" in line for line in lines):
                continue
            levels, last = heading_levels(lines), {}
            for text, (i, begin), (end, column) in inline_code(lines)[1]:
                if i != end or levels[i]:
                    continue
                if text[:1] == text[-1:] == " " and text.strip():
                    text = text[1:-1]
                # The text of an operation can begin on the line of its label: the column is that of the file.
                shift = len(bare(whole[at + i])) - len(bare(lines[i])) if whole else 0
                before, last[i] = last.get(i), None
                has_id = RE_ID_BEHIND.match(lines[i], column)
                line = bare(whole[at + i] if whole else lines[i])
                elements = against.elements(text[len("specs/"):], what == "reason") if text.startswith("specs/") else None
                if elements is not None:
                    meant = [m for m in elements if before and m.kind != "SPEC" and m.name == before.text]
                    if meant:
                        if before in places:
                            places.remove(before)
                        before.meant, before.path = meant, text[len("specs/"):]
                        references_.append(before)
                    elif not has_id:
                        places.append(Mention(file, at + i, column + shift, text, "path", line, [m for m in elements if m.kind == "SPEC"]))
                    continue
                if has_id:
                    continue
                last[i] = mention = Mention(file, at + i, column + shift, text, "title", line, [
                    m for m in against.elements(own, what == "reason") or () if m.kind != "SPEC" and m.name == text])
                if mention.meant:
                    places.append(mention)
        return references_, [p for p in places if not project.staged_at(p.file)]
    return project.once("earlier references", find)


class Need:
    """What of a project is in an earlier format: what can be converted, and what is left and why."""

    def __init__(self, project):
        found = earlier_references(project)[0]
        self.lacking = [(path, what) for path, what in project.without_ids() if not project.gets_no_ids(path)]
        self.references = [r for r in found if r.target and not project.staged_at(r.file)]
        self.unresolved = [r for r in found if not r.target and not project.staged_at(r.file)]
        self.earlier = [(change, cap, d) for change in project.pending() for cap, d in project.deltas(change) if d.earlier()]
        self.unknown = [path for path, spec in sorted(project.living().specs.items()) if not spec.heading]
        self.staged = []                # (path, unit, what of it is in an earlier form)
        lacking = dict(project.without_ids())
        for path in sorted(project.living().specs):
            unit, held = project.staged_at("specs/" + path), sum(1 for r in found if r.file == "specs/" + path)
            parts = (["%d without an ID" % len(lacking[path])] if path in lacking else []) \
                + (["%d reference(s) by title and path" % held] if held else [])
            if unit and parts:
                self.staged.append((path, unit, ", ".join(parts)))

    def __bool__(self):
        return bool(self.lacking or self.references)

    def show(self):
        for path, what in self.lacking:
            print("  specs/%s: %d without an ID" % (path, len(what)))
        for r in self.references:
            print("  %s, %s" % (r.file, r))

    def show_left(self):
        """What stays in an earlier form or is not recognized. Returns whether anything is in an earlier form."""
        left = bool(self.unresolved or self.earlier or self.staged)
        if left:
            print("\nIN AN EARLIER FORMAT, AND NOT CONVERTED NOW")
        for r in self.unresolved:
            print("  %s, %s" % (r.file, r))
        for change in dict.fromkeys(change for change, _, _ in self.earlier):
            print("  changes/%s/: written in the earlier format: %s. No conversion changes that: Hive's\n    `specify` skill defines the "
                  "change again from what the specifications hold now" % (
                      change, ", ".join("specs/" + cap for name, cap, _ in self.earlier if name == change)))
        for path, unit, what in self.staged:
            print("  specs/%s: %s. It belongs to the migration unit staged in changes/%s/ and is left until\n    Hive's `migrate` "
                  "skill has settled that unit" % (path, what, unit.name))
        if self.unknown:
            print("\nIN A FORM THAT IS NOT RECOGNIZED")
        for path in self.unknown:
            print("  specs/%s: it has no title '# <Title>', so it cannot be identified. It is no sign of an earlier format, and "
                  "is left as it is" % path)
        return left


# ---------------------------------------------------------------------- commands

def show(problem, indent="  - "):
    print(indent + problem.replace("\n", "\n" + " " * len(indent)))


def held_up(project, *changes):
    """While a living specification lacks an ID, nothing is done with a change that has deltas. Says so."""
    lacking = project.without_ids()
    if not lacking or not any(project.capabilities(change) for change in changes):
        return False
    print("Not done: specifications in specs/ lack IDs. Until they have them, no change to specifications is completed, "
          "judged,\nprojected or consolidated, also when it does not concern them.")
    print_lacking(lacking)
    return True


UPGRADE = "Hive's `upgrade` skill converts them, or says why it cannot, when the user starts it."
REDEFINE = "Hive's `specify` skill defines the change again from what the specifications hold now."


def print_lacking(lacking):
    for path, what in lacking:
        print("  specs/%s: %d without an ID" % (path, len(what)))
    print("`validate` without a change names each of them. " + UPGRADE)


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
    unit = project.unit(args.change)
    if unit:
        for line in unit.report(details=True):
            print(line)
        print("The migration unit: %s." % unit.statement())
        if project.without_ids():
            print("Whether its deltas fit was not judged. This is a comparison of content, not a validation that succeeded.")
    if held_up(project, args.change):
        return 1
    if unit:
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
        if collection_of(path) is None:
            fault(here, "it stands %s: it is a specification without a kind. Nothing is moved" % OUTSIDE)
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
        for what, req, scn, lines, _ in spec.texts():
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
                problem = problem or wrong_direction(path, ids[ident])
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
    for r in earlier_references(project)[0]:
        fault(r.file, "a reference by title and path, as they were written before elements had IDs, in %s" % r)
    waiting = []
    for change in project.pending():
        for cap, d in project.deltas(change):
            if lacking and d.earlier():
                fault("changes/%s/specs/%s" % (change, cap), "it is written in the earlier format. " + REDEFINE + "\n"
                      + earlier_marks(d.earlier()))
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
    if lacking or any(r.target for r in earlier_references(project)[0]):
        print("What lacks IDs, and a reference by title and path whose target is resolved: " + UPGRADE)
    if found:
        print("%d fault(s) in %d place(s). No file was changed." % (len(found), len(set(found))))
        return 1
    print("No fault found in %d specification(s) and %d pending change(s)." % (len(living.specs), len(project.pending())))
    return 0


def below_specs(path):
    """A path as `project` and `overview` take it: below specs/, or with specs/ in front as the output names it."""
    return path[len("specs/"):] if path.startswith("specs/") else path


def carried(change, order):
    """In words, which deltas a state holds."""
    return "with the deltas of '%s'%s carried out" % (
        change, " and of its prerequisites (%s)" % ", ".join(order) if order else "")


def unavailable(project, change):
    """Why there is no projected state for a change, in one line each; empty where there is one."""
    order = project.prerequisites(change)[0]
    lacking = project.without_ids()
    if lacking and any(project.capabilities(c) for c in order + [change]):
        return ["specifications in specs/ lack IDs, and no delta is carried out until they have them: "
                + ", ".join("specs/" + path for path, _ in lacking)]
    problems = project.base(change)[1]
    if problems:
        return problems
    return ["changes/%s/specs/%s: %s" % (change, cap, p.split("\n")[0].rstrip(":"))
            for cap, o in sorted(project.carry_out(change).deltas.items()) for p in o.problems]


def concerned(project, changes):
    """What the deltas of these changes are for, read from the deltas alone: the paths of the living specifications, and
    the deltas whose specification does not stand in specs/. The ID a delta targets says which one it is; its path is
    asked only where it names none."""
    paths, elsewhere = set(), []
    for change in changes:
        for cap, d in project.deltas(change):
            found = [e.path for e in project.living().find(d.target)] if d.target else \
                [cap] if cap in project.living().specs and not d.new else []
            paths.update(found)
            if not found:
                elsewhere.append("changes/%s/specs/%s" % (change, cap))
    return paths, elsewhere


def cmd_overview(project, args):
    """The first level of finding what applies: titles and Purposes, and on demand the names of requirements."""
    living, behind, elsewhere, status = project.living(), set(), [], 0
    if args.change is None:
        specs = living.specs
        print("The specifications as they stand in specs/.")
    else:
        project.change_dir(args.change)
        order = project.prerequisites(args.change)[0]
        reasons = unavailable(project, args.change)
        if not reasons:
            specs = project.carry_out(args.change).state.specs
            print("The specifications %s." % carried(args.change, order))
        else:
            status, specs = 1, living.specs
            behind, elsewhere = concerned(project, order + [args.change])
            print("There is no projected state for '%s':" % args.change)
            for reason in reasons:
                show(reason)
            print("The specifications are shown as they stand in specs/. Those marked NOT PROJECTED do not hold what the "
                  "deltas do to them.")
            for delta in elsewhere:
                print("Not shown, because no specification in specs/ belongs to it: " + delta)

    def entry(path):
        spec = specs[path]
        title = "(no title)" if spec.heading is None else spec.title + (" [%s]" % spec.id if spec.id else "")
        print("specs/%s: %s%s" % (path, title, " NOT PROJECTED" if path in behind else ""))
        return spec

    if args.names:
        for path in dict.fromkeys(below_specs(p) for p in args.names):
            print()
            if path not in specs:
                status = 1
                print("specs/%s: no such specification in this state" % path)
                continue
            spec = entry(path)
            for r in spec.reqs:
                print("  - " + r.name + (" [%s]" % r.id if r.id else ""))
            if not spec.reqs:
                print("  (no requirements)")
            for problem in spec.problems:
                status = 1
                print("  not read: " + problem)
        return status
    groups = [(kind, kind.upper()) for kind in ([args.kind] if args.kind else COLLECTIONS)]
    for kind, title in groups + [(None, "WITHOUT A KIND, " + OUTSIDE)]:
        paths = sorted(path for path in specs if collection_of(path) == kind)
        if not paths and kind is None:
            continue
        print("\n" + title + ("" if paths else "\n(none)"))
        for path in paths:
            purpose = "".join(entry(path).purpose() or ()).strip()
            print("  " + purpose.replace("\n", "\n  ") if purpose else "  (no Purpose)")
            if not purpose or kind is None:
                status = 1
    return status


def cmd_project(project, args):
    project.change_dir(args.change)
    if held_up(project, args.change):
        return 1
    outcome = project.carry_out(args.change)
    results = outcome.deltas
    chosen = sorted(results)
    if args.capability:
        wanted = below_specs(args.capability)
        chosen = [cap for cap, o in results.items() if o.path == wanted]
        if not chosen and wanted in results and results[wanted].path is None:
            chosen = [wanted]           # its delta does not say which specification it is for
        if not chosen:
            shown = show_untargeted(project, args.change, wanted)
            if shown is not None:
                return shown
            if wanted not in results:
                raise HiveError("no specification stands at specs/%s %s" % (
                    wanted, carried(args.change, project.prerequisites(args.change)[0])))
            chosen = [wanted]           # the path of the delta, where the specification was moved since
    if args.base:
        return show_before(project, args.change, chosen)
    if any(o.problems for o in results.values()):
        return show_unfit(project, args.change, outcome, chosen)
    for cap in chosen:
        show_specification(results[cap].path or cap, "with the change carried out", results[cap].result)
    return 0


def show_specification(path, state, spec):
    print("===== specs/%s (%s) =====" % (path, state))
    print(spec.render() if spec else "(the specification is removed)\n", end="")


def show_unfit(project, change, outcome, chosen):
    """What is shown of a change that does not fit: every problem, and the product specifications as the change leaves them
    where no problem bears on them."""
    print("'%s' does not fit, so there is no projected state, and nothing is shown as standing with it carried out:" % change)
    if project.base(change)[0] is None:
        for p in project.base(change)[1]:           # the same for every delta
            show(p)
        return 1
    for cap, o in sorted(outcome.deltas.items()):
        if o.problems:
            print("changes/%s/specs/%s:" % (change, cap))
            for p in o.problems:
                show(p)
    if not outcome.product_established():
        print("The product specifications are not shown either: it is not established that every problem leaves them untouched.")
        return 1
    product = [cap for cap in chosen if collection_of(outcome.deltas[cap].path or cap) == "product"]
    for cap in chosen:
        if cap not in product:
            print("Not shown, because it is no product specification: specs/%s" % (outcome.deltas[cap].path or cap))
    if product:
        print("No problem bears on the product specifications. What follows is for inspection only: it is not the projected "
              "state, and no validation that succeeded.")
    for cap in product:
        show_specification(outcome.deltas[cap].path, "for inspection only, not the projected state", outcome.deltas[cap].result)
    return 1


def show_before(project, change, chosen):
    """The specifications the change targets as its prerequisites leave them. Whether its deltas fit makes no difference."""
    state, problems = project.base(change)
    if state is None:
        for p in problems:
            show(p)
        return 1
    status, shown = 0, []
    for cap, d in sorted(project.deltas(change), key=lambda pair: pair[0]):
        if cap not in chosen:
            continue
        found = [e.path for e in state.find(d.target)] if d.target else [cap] if d.new or cap in state.specs else []
        if len(found) != 1 or not d.new and d.heading and d.heading.damage:
            status = 1
            print("changes/%s/specs/%s: it cannot be told which specification this delta is for: %s" % (
                change, cap, "the ID in its title is damaged" if d.heading and d.heading.damage else
                "'%s' is held by %s" % (d.target, "more than one: " + ", ".join("specs/" + p for p in found) if found else
                                        "no specification") if d.target else "it names none, and none stands at its path"))
        else:
            shown.append((found[0], None if d.new else state.specs[found[0]]))
    for path, spec in shown:            # after every message, so that none is taken for a part of a specification
        print("===== specs/%s (before the change) =====" % path)
        print(spec.render() if spec else "(the specification does not exist yet)\n", end="")
    return status


def show_untargeted(project, change, path):
    """A specification the change has no delta for, as its prerequisites leave it. The status, or None where no
    specification stands at the path in that state."""
    order = project.prerequisites(change)[0]
    if held_up(project, *order):
        return 1
    state, problems = project.base(change)
    if state is None:
        print("===== specs/%s (not shown: '%s' has no delta for it, and what its prerequisites leave is not known) =====" % (path, change))
        for p in problems:
            show(p)
        return 1
    if path not in state.specs:
        return None
    text = state.specs[path].render()
    unaltered = path in project.living().specs and text == project.living().specs[path].render()
    print("===== specs/%s (%s; '%s' has no delta for it) =====" % (
        path, "as it stands in specs/" if unaltered else "with the prerequisites of the change carried out", change))
    print(project.read_exact(os.path.join(project.specs, path)) if unaltered else text, end="")
    return 0


def cmd_consolidate(project, args):
    if args.put_back is not None:
        if args.keep or args.dry_run:
            raise HiveError("--put-back goes with neither --keep nor --dry-run")
        return put_back(project, args.change, args.put_back)
    project.change_dir(args.change)
    if held_up(project, args.change):
        return 1
    unit = project.unit(args.change)
    if unit and args.keep:
        print("Not consolidated: nothing is kept for a migration unit; `withdraw` removes the part of one that was written. "
              "Nothing was changed.")
        return 1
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
        rest.specs.update({unit.where(cap): unit.without(project, cap)[0] for cap in standing if cap in unit.additions})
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
    kept, written = None, False
    try:
        if args.keep:
            kept = keep(project, args.change, plan)
        written = write(project.specs, plan, "Not consolidated")
    except OSError as error:
        print("Not consolidated: what the specifications hold could not be kept (%s). Nothing was changed." % error)
    finally:
        if kept and not written:        # kept contents exist only for a consolidation that stands
            shutil.rmtree(kept, ignore_errors=True)
    if not written:
        return 1
    for path, (_, what) in sorted(plan.items()):
        print("%s: specs/%s" % (what, path))
    if kept:
        print("Kept, to put this consolidation back should the closing fail: %s" % kept)
        print("`consolidate %s --put-back <that folder>` puts specs/ back while it is as this consolidation left it, and "
              "removes the folder." % args.change)
    if standing:
        print("Untouched, because they stood there exactly as staged: " + ", ".join("specs/" + unit.where(p) for p in standing))
    if unit:
        print("The migration unit is written completely.")
    print("The change folder and the other changes were not touched.")
    return 0


# ------------------------------------------------ putting a consolidation back

KEPT = "consolidation.json"


def keep(project, change, plan):
    """Keep what each file of a consolidation holds and what the consolidation writes there, in a new folder in the
    system's temporary directory, which has to lie outside the project. Returns the folder. It serves to put this one
    consolidation back and nothing else."""
    root, outside = os.path.realpath(project.root), os.path.realpath(tempfile.gettempdir())
    if outside == root or outside.startswith(root + os.sep):
        raise HiveError("what is kept belongs outside the project: the temporary directory %s lies in it. Name another "
                        "with TMPDIR. Nothing was changed" % outside)
    folder = tempfile.mkdtemp(prefix="hive.kept.", dir=outside)
    try:
        files = []
        for n, (path, (text, _)) in enumerate(sorted(plan.items())):
            full, before = os.path.join(project.specs, *path.split("/")), None
            if os.path.isfile(full):
                with open(full, "rb") as f:
                    before = f.read()
            entry = {"path": path, "before": None, "after": None}
            for which, data in (("before", before), ("after", None if text is None else encode(text))):
                if data is not None:
                    entry[which] = "%d.%s" % (n, which)
                    with open(os.path.join(folder, entry[which]), "xb") as f:
                        f.write(data)
            files.append(entry)
        with open(os.path.join(folder, KEPT), "x", encoding="utf-8") as f:
            json.dump({"change": change, "files": files}, f, indent=1)
    except BaseException:
        shutil.rmtree(folder, ignore_errors=True)
        raise
    return folder


def kept_for(change, folder):
    """What a folder keeps for a consolidation of this change: (path, bytes before, bytes after) for each file, with
    None where the file was not there. None when it keeps nothing for it, or that cannot be read."""
    def content(name):
        if name is None:
            return None
        if not isinstance(name, str) or os.path.basename(name) != name:
            raise ValueError(name)
        with open(os.path.join(folder, name), "rb") as f:
            return f.read()
    try:
        with open(os.path.join(folder, KEPT), encoding="utf-8") as f:
            record = json.load(f)
        if record["change"] != change:
            return None
        entries = [(e["path"], content(e["before"]), content(e["after"])) for e in record["files"]]
        if any(not isinstance(path, str) or not path or set(path.split("/")) & {"", ".", ".."} for path, _, _ in entries):
            return None                     # nothing outside specs/ is ever written from it
        return entries
    except (OSError, ValueError, KeyError, TypeError):
        return None


def put_back(project, change, folder):
    """Put the living specifications back to what they held before a consolidation that kept it, when every one of
    them still is as that consolidation left it. Reads only the folder and specs/, nothing of the change folder."""
    refused = "Not put back: %s. Nothing was changed."
    if RE_STAGED.match(change) or project.unit(change):
        print(refused % ("'%s' is the staging directory of a migration unit; `withdraw` removes the part of one that was "
                         "written" % change))
        return 1
    entries = kept_for(change, folder)
    if entries is None:
        print(refused % ("%s holds nothing that a consolidation of '%s' kept, or it cannot be read" % (folder, change)))
        return 1
    plan, differs = [], []
    for path, before, after in entries:
        full, now = os.path.join(project.specs, *path.split("/")), None
        if os.path.isfile(full):
            with open(full, "rb") as f:
                now = f.read()
        elif os.path.lexists(full):
            now = False                     # something else stands there
        if now != after:
            differs.append("specs/%s %s" % (path, "is there again, which the consolidation deleted" if after is None else
                                            "is gone" if now is None else "no longer holds what the consolidation wrote"))
        plan.append((full, before))
    stays = "What was kept stays in %s" % folder
    if differs:
        print(refused % "; ".join(differs))
        print(stays)
        return 1
    try:
        write_files(plan, prune=project.specs)
    except WriteFailed as error:
        print("Not put back: %s." % error)
        print(stays)
        return 1
    for path, before, after in entries:
        print("%s: specs/%s" % ("removed" if before is None else "there again" if after is None else "put back", path))
    try:
        shutil.rmtree(folder)
        print("What was kept in %s was removed." % folder)
    except OSError as error:
        print("What was kept could NOT be removed (%s). It lies in %s" % (error, folder))
    print("Every living specification of that consolidation holds what it held before it. Nothing else was touched.")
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
        plan, said = {}, []
        for cap in unit.having("stands"):
            path = unit.where(cap)
            if cap not in unit.additions:
                plan[path] = (None, "removed")
                said.append("removed: specs/%s" % path)
                continue
            held = project.living().specs[path]
            if held.render().rstrip("\r\n") != project.read_exact(os.path.join(project.specs, *path.split("/"))).rstrip("\r\n"):
                print(refused % ("specs/%s holds text that would be lost: %s" % (path, "; ".join(held.problems))))
                return 1
            ops = unit.additions[cap][1].ops
            plan[path] = (unit.without(project, cap)[1], "changed")
            said.append("removed from specs/%s: %s" % (path, ", ".join(
                named("requirement", op.name, op.creates) for op in ops if op.what == "requirement")))
            if any(op.what == "Purpose" for op in ops):
                said.append("the Purpose of specs/%s is what it was before the unit" % path)
        if not write(project.specs, plan, "Not withdrawn", prune=project.specs):
            return 1
        for line in said:
            print(line)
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
                                    "completed, and no Before is made for it. " + REDEFINE + "\n" + earlier_marks(d.earlier()))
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


def missing_ids(project, new, skip=()):
    """Path -> [(line number, line, kind, name, the new ID)] for each heading in specs/ that has no ID, in their order.
    `new(kind, path, line, name of the requirement a scenario stands under)` gives the ID."""
    out = {}
    for path, spec in sorted(project.living().specs.items()):
        text = project.read_exact(os.path.join(project.specs, path))
        lines = to_lines(text[1:] if text.startswith("\ufeff") else text)
        for req, scn, heading in spec.elements() if path not in skip else ():
            if heading.lacks:
                kind, at = "SCN" if scn else "REQ" if req else "SPEC", scn.at if scn else req.at if req else spec.title_at
                out.setdefault(path, []).append(
                    (at, lines[at], kind, heading.name, new(kind, path, bare(lines[at]), req.name if scn else None)))
    return out


def assign_living(project):
    """Add the missing IDs to the headings in specs/, and nothing else."""
    ids, plan, faults = Ids(project), {}, []
    given = missing_ids(project, lambda kind, *_: ids.new(kind))
    for path, spec in sorted(project.living().specs.items()):
        if not spec.heading:
            faults.append("specs/%s: it has no title '# <Title>', so it cannot be identified" % path)
        faults += ["specs/%s: %s" % (path, p) for p in spec.problems]
        for req, scn, heading in spec.elements():
            if heading.damage:
                faults.append("specs/%s: the heading of %s holds %s: '%s'. It was left as it is" % (
                    path, named(KIND["SCN" if scn else "REQ" if req else "SPEC"], heading.name, None), heading.damage, heading.text))
    for path, found in given.items():
        text = project.read_exact(os.path.join(project.specs, path))
        bom = "\ufeff" if text.startswith("\ufeff") else ""
        lines = to_lines(text[len(bom):])
        for at, line, _, _, ident in found:
            lines[at] = add_id(line, ident)
        plan[path] = (bom + "".join(lines), "changed")
    if plan and not write(project.specs, plan, "No ID was added"):
        return 1
    for path, found in given.items():
        print("specs/" + path)
        for _, _, kind, name, ident in found:
            print("  %s %s" % (named(KIND[kind], name, None), ident))
    print("%d ID(s) added in %d file(s)." % (sum(map(len, given.values())), len(given)))
    for f in faults:
        show(f)
    return 1 if faults else 0


# ------------------------------------------------------------- converting an earlier format

LEAVE = "leave as written"
ABOUT = ("Made by `hive.py upgrade --prepare`. For each entry of `places`, set `answer` to one of the IDs under `elements`, or to "
         "\"%s\". Change nothing else. Nothing reads this file once the conversion is written." % LEAVE)

NOT_LISTED = "%s: the answer '%s' is none of the elements listed for this place"
OVERTAKEN = ("%s: the answer for `%s` is '%s', and what this conversion puts in makes it a reference to %s.\nLeft like that, the "
             "next run would find it again, so nothing is written while the two disagree. Ask the user and tell them what was\n"
             "found: their answer is not changed without their word. To have it converted, the answer is %s. To keep it as "
             "written,\nthe conversion waits until the sentence or its change is settled with Hive's `specify` skill.")

# An ID that is put into a line: the file, the line and the column in it as they were read, the ID, why it is put there
# ("heading", "reference", "place" or "Before"), the words it is put behind, and the element it is for.
Put = collections.namedtuple("Put", "file at column id why words meant")


class Faults(Exception):
    """Why there is no prepared conversion."""

    def __init__(self, faults):
        super().__init__()
        self.faults = faults


def digest(text):
    return hashlib.sha256(encode(text)).hexdigest()


def conversion_inputs(project):
    """Path -> text of everything a conversion is prepared from: specs/, each delta in changes/ and each idea.md there."""
    paths = ["specs/" + p for p in project.markdown(project.specs)]
    for name in sorted(os.listdir(project.changes)) if os.path.isdir(project.changes) else ():
        paths += ["changes/%s/specs/%s" % (name, p) for p in project.markdown(os.path.join(project.changes, name, "specs"))]
        if name in project.pending() and os.path.isfile(os.path.join(project.changes, name, "idea.md")):
            paths.append("changes/%s/idea.md" % name)
    return {path: project.read_exact(os.path.join(project.root, *path.split("/"))) for path in paths}


def put_in(text, puts):
    """The text with each ID in brackets behind the words it is for."""
    bom = "\ufeff" if text.startswith("\ufeff") else ""
    lines = to_lines(text[len(bom):])
    for p in sorted(puts, key=lambda p: (p.at, p.column), reverse=True):
        lines[p.at] = "%s [%s]%s" % (lines[p.at][:p.column], p.id, lines[p.at][p.column:])
    return bom + "".join(lines)


def taken_out(text, puts):
    """The text without exactly these IDs, or None where one of them does not stand in its place."""
    bom = "\ufeff" if text.startswith("\ufeff") else ""
    lines = to_lines(text[len(bom):])
    for p in sorted(puts, key=lambda p: (p.at, p.column)):      # the earlier ones in the line are out already
        piece = " [%s]" % p.id
        if p.at >= len(lines) or not lines[p.at].startswith(piece, p.column):
            return None
        lines[p.at] = lines[p.at][:p.column] + lines[p.at][p.column + len(piece):]
    return bom + "".join(lines)


def additions(old, new):
    """[(column in the old line, ID)] of the IDs the new line has in addition, or None when it differs in anything else."""
    out, i, j = [], 0, 0
    while j < len(new):
        m = RE_ADDED_ID.match(new, j)
        if m and not old.startswith(m.group(0), i):
            out.append((i, m.group(1)))
            j = m.end()
        elif i < len(old) and old[i] == new[j]:
            i, j = i + 1, j + 1
        else:
            return None
    return out if i == len(old) else None


def starting_points(project):
    """(file, line of the operation) -> (operation, delta, what it starts from now or None) for each Before of a pending delta."""
    out = {}
    for change in project.pending():
        base = project.base(change)[0] if project.capabilities(change) else None
        for cap, d in project.deltas(change):
            for op in () if d.earlier() else d.ops:
                if op.before is None:
                    continue
                found = base.find(op.target) if base and op.target and not id_problem(op.target, (TARGETS[op.what],)) else ()
                out["changes/%s/specs/%s" % (change, cap), op.at] = (
                    op, d, present_content(op, found[0]) if len(found) == 1 else None)
    return out


def matches(point):
    op, _, now = point
    return now is not None and content(op.before) == content(now)


class Request:
    """The file that carries the IDs drawn for headings and the answers to the places from one call to the next."""

    def __init__(self, path):
        self.path, self.new = path, not os.path.exists(path)
        self.data = {"about": ABOUT, "headings": [], "places": [], "files": {}, "prepared": None}
        if self.new:
            return
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            sound = all(isinstance(data[k], type(v)) for k, v in self.data.items() if v is not None) \
                and all({"file", "heading", "below", "id"} <= set(h) for h in data["headings"]) \
                and all({"place", "words", "line", "answer"} <= set(p) for p in data["places"])
        except (OSError, ValueError, KeyError, TypeError) as error:
            raise HiveError("%s cannot be read as a request file: %s" % (path, error))
        if not sound:
            raise HiveError("%s is no request file of this command. It was not changed" % path)
        self.data = data

    def changed(self, inputs):
        """What is no longer as it was when the file was written, in words."""
        if self.new:
            return []
        before, now = self.data["files"], {path: digest(text) for path, text in inputs.items()}
        return ["%s %s" % (p, "is new" if p not in before else "is gone" if p not in now else "changed")
                for p in sorted(set(before) | set(now)) if before.get(p) != now.get(p)]

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(json.dumps(self.data, indent=2, ensure_ascii=True) + "\n")


class Conversion:
    """The whole conversion as texts in memory. Nothing is written to the project here."""

    def __init__(self, root, request, writing=False):
        self.request, self.writing = request, writing
        self.inputs = conversion_inputs(Project(root))
        self.project = Project(root, self.inputs)
        self.need = Need(self.project)
        self.changed = request.changed(self.inputs)
        self.assigned = {}              # (path below specs/, line) -> the ID its heading gets
        self.puts, self.open, self.left, self.closed = [], [], [], []
        self.now_match, self.awaited, self.accepted = [], [], []
        self.texts, self.prepared = {}, None

    def run(self):
        if not self.need:
            return self
        self.headings()
        self.references()
        self.places()
        if self.open:
            return self
        self.follow()
        while self.newly_resolved():
            self.follow()
        faults = [NOT_LISTED % (p.key, answer) for p, answer in self.awaited if p not in [a for a, _ in self.accepted]]
        if faults:
            raise Faults(faults)
        self.verify()
        return self

    # ---- what is put where

    def headings(self):
        """The IDs of headings: those the request file holds, so that every run gives the same ones."""
        recorded, ids, entries, faults = list(self.request.data["headings"]), Ids(self.project), [], []

        def ident(kind, path, line, below):
            entry = {"file": "specs/" + path, "heading": line, "below": below}
            known = next((h for h in recorded if {k: h[k] for k in entry} == entry), None)
            if known is None and self.writing:
                faults.append("%s: '%s' has no ID in the request file" % (entry["file"], line))
            if known is not None:
                recorded.remove(known)
                if id_problem(str(known["id"]), (kind,)) or known["id"] in ids.used:
                    faults.append("%s: '%s' of the request file is no unused ID for '%s'" % (entry["file"], known["id"], line))
                ids.used.add(known["id"])
            entry["id"] = known["id"] if known else ids.new(kind)
            entries.append(entry)
            return entry["id"]

        skip = [path for path in self.project.living().specs if self.project.gets_no_ids(path)]
        for path, found in missing_ids(self.project, ident, skip).items():
            for at, line, kind, name, new in found:
                self.assigned[path, at] = new
                self.puts.append(Put("specs/" + path, at, len(line.rstrip()), new, "heading", bare(line), named(KIND[kind], name, None)))
        if faults:
            raise Faults(faults)
        self.request.data["headings"] = entries

    def ident(self, meant):
        """The ID that is put behind a title or a path that means this element."""
        return meant.id or self.assigned[meant.path, meant.at]

    def said(self, meant):
        """The element with the ID that is put there, also when it gets that ID in this conversion."""
        return str(Meant(meant.path, meant.kind, meant.name, self.ident(meant), None, meant.above))

    def references(self):
        for r in self.need.references:
            self.puts.append(Put(r.file, r.at, r.column, self.ident(r.target), "reference", r.text, self.said(r.target)))

    def places(self):
        """Every place gets exactly one answer: from the request file, or none yet. Answers are kept where files changed
        since, as long as the line they are for did not."""
        given, faults, entries, by_key = self.request.data["places"], [], [], {}
        for entry in given:
            if by_key.setdefault(entry["place"], entry) is not entry:
                faults.append("%s is in the request file more than once" % entry["place"])
        places = earlier_references(self.project)[1]
        keys = {p.key for p in places}
        strict = not self.request.new and not self.changed
        if strict:
            faults += ["%s is in the request file, and the files hold no such place" % k for k in by_key if k not in keys]
        for p in places:
            choice = {self.ident(m): m for m in p.meant if not m.why}
            entry = by_key.get(p.key)
            if not strict and (entry is None or entry["line"] != p.line):       # the line may have moved
                column = p.key.rsplit(":", 1)[1]
                moved = [e for e in given if (e["line"], e["words"]) == (p.line, p.text) and e["place"].startswith(p.file + ":")
                         and e["place"].endswith(":" + column)]
                entry = moved[0] if len(moved) == 1 else None
            answer = entry["answer"] if entry else None
            if entry is None and strict:
                faults.append("%s has no entry in the request file" % p.key)
            elif answer is not None and answer != LEAVE and not (isinstance(answer, str) and answer in choice):
                if strict and choice and isinstance(answer, str):       # it can be what is resolved only with the conversion
                    self.awaited.append((p, answer))
                else:
                    faults += [NOT_LISTED % (p.key, answer)] if strict else []
                    answer = None
            elif answer is None and not choice:
                answer = LEAVE
            new = {"place": p.key, "words": p.text, "line": p.line, "elements": {i: self.said(m) for i, m in choice.items()}, "answer": answer}
            if not choice:
                new["no element"] = "; ".join(sorted({m.why for m in p.meant if m.why})) or "none stands there"
            entries.append(new)
            if answer is None:
                self.open.append(p)
            elif answer == LEAVE:
                self.left.append(p)
            elif answer in choice:
                self.closed.append((p, choice[answer]))
                self.puts.append(Put(p.file, p.at, p.column, answer, "place", p.text, self.said(choice[answer])))
        if faults:
            raise Faults(faults)
        self.request.data["places"] = entries

    # ---- the prepared state

    def prepare(self):
        by_file = {}
        for p in self.puts:
            by_file.setdefault(p.file, []).append(p)
        self.texts = {file: put_in(self.inputs[file], puts) for file, puts in by_file.items()}
        self.prepared = Project(self.project.root, dict(self.inputs, **self.texts))

    def follow(self):
        """Each Before that matched gets what the text it quotes got. A change can build on another whose Before has to
        follow first, so this is repeated until nothing is added."""
        points, own = starting_points(self.project), list(self.puts)
        followed = {}
        for _ in range(len(self.project.pending()) + 1):
            self.puts = own + [p for puts in followed.values() for p in puts]
            self.prepare()
            found = {}
            for key, (_, _, now) in starting_points(self.prepared).items():
                if matches(points[key]) and now is not None:
                    puts = self.of_before(key[0], points[key][0], points[key][1], now)
                    if puts:
                        found[key] = puts
            if found == followed:
                return
            followed = found

    def newly_resolved(self):
        """Takes in the references that are resolved only with what the conversion puts in: a change can then be carried out
        that could not before. Returns whether there was one more. A place that somebody answered is taken in only with the
        answer that names this element. Where there was no element to choose, nobody decided anything."""
        def key(r):
            return r.file, r.at, r.column
        known, new, faults = {key(r) for r in self.need.references}, [], []
        answered = {key(p): (p, answer) for p, answer in [(p, LEAVE) for p in self.left if any(not m.why for m in p.meant)] + self.awaited}
        for r in Need(self.prepared).references:
            shift = 0                   # the column in the file, without what is put in before it
            for p in sorted((p for p in self.puts if (p.file, p.at) == (r.file, r.at)), key=lambda p: p.column):
                shift += len(p.id) + 3 if p.column + shift < r.column else 0
            r.column -= shift
            if key(r) not in known:
                place, answer = answered.get(key(r), (None, None))
                if place and answer != r.target.id:
                    faults.append(OVERTAKEN % (place.key, r.text, answer, r.target, r.target.id))
                elif place:
                    self.accepted.append((place, r.target))
                new.append(r)
                self.puts.append(Put(r.file, r.at, r.column, r.target.id, "reference", r.text, str(r.target)))
        if faults:
            raise Faults(faults)
        self.need.references += new
        taken = {key(r) for r in new}
        self.need.unresolved = [r for r in self.need.unresolved if key(r) not in taken]
        self.left = [p for p in self.left if key(p) not in taken]
        return bool(new)

    @staticmethod
    def of_before(file, op, d, now):
        """What is put into the lines of a Before so that it quotes what stands there now."""
        begin, _ = op.before_at
        first = begin if RE_LABEL.match(bare(d.lines[begin])).group(2) else begin + 1
        raw, old, new, out = op.before.split("\n"), content(op.before), content(now), []
        while raw and blank(raw[0]):
            raw.pop(0)
            first += 1
        if len(old) != len(new):
            raise Faults(["%s: what %s starts from would get another number of lines" % (file, op.label())])
        for i, (a, b) in enumerate(zip(old, new)):
            added = additions(a, b)
            if added is None:
                raise Faults(["%s: what %s starts from would change in more than its IDs" % (file, op.label())])
            shift = len(bare(d.lines[first + i])) - len(a)
            out += [Put(file, first + i, shift + column, ident, "Before", a, op.label()) for column, ident in added]
        return out

    # ---- the verification

    def verify(self):
        """Compares the prepared state with the files and with what was to be done, and not with how it was done."""
        faults, by_file = [], {}
        for p in self.puts:
            by_file.setdefault(p.file, []).append(p)
        for file, text in self.texts.items():
            if taken_out(text, by_file[file]) != self.inputs[file]:
                faults.append("%s: without what is added it is not the file that was read" % file)

        wanted = {("specs/" + path, at): i for (path, at), i in self.assigned.items()}
        lacking = {("specs/" + path, (s or r).at if r else spec.title_at)
                   for path, spec in self.project.living().specs.items() if not self.project.gets_no_ids(path)
                   for r, s, heading in spec.elements() if heading.lacks}
        stands = {("specs/" + path, (s or r).at if r else spec.title_at): heading.id
                  for path, spec in self.prepared.living().specs.items() for r, s, heading in spec.elements()}
        for place in sorted(lacking | set(wanted)):
            if place not in wanted or stands.get(place) != wanted[place]:
                faults.append("%s, line %d: the heading does not hold the ID it was to get" % (place[0], place[1] + 1))

        found = {}
        for file, against, _, what, lines, at, whole in every_text(self.prepared):
            for i, line in enumerate(without_code(lines)):
                for m in RE_REFERENCE.finditer(line):
                    shift = len(bare(whole[at + i])) - len(bare(lines[i])) if whole else 0
                    found[file, at + i, m.start() + shift] = (m.group(1), against, what)
        settled = [(r, r.target) for r in self.need.references] + self.closed
        for mention, meant in settled:
            column = mention.column + 1 + sum(len(p.id) + 3 for p in by_file.get(mention.file, ())
                                              if p.at == mention.at and p.column < mention.column)
            ident, against, what = found.get((mention.file, mention.at, column), (None, None, None))
            held = [m for m in against.elements(meant.path, what == "reason") or () if m.id == ident] if ident else []
            if len(held) != 1 or not held[0].same(meant):
                faults.append("%s: `%s` does not refer to %s afterwards" % (mention.key, mention.text, meant))
        if len([p for p in self.puts if p.why != "Before"]) != len(lacking) + len(settled):
            faults.append("%d additions were to be made, and %d would be" % (
                len(lacking) + len(settled), len([p for p in self.puts if p.why != "Before"])))

        points = starting_points(self.prepared)
        for key, before in starting_points(self.project).items():
            if matches(before) and not matches(points[key]):
                faults.append("%s: the Before of %s matched, and would no longer match" % (key[0], before[0].label()))
            elif matches(points[key]) and not matches(before) and before[2] is not None:
                self.now_match.append("%s: %s" % (key[0], before[0].label()))

        after = Need(self.prepared)
        faults += ["specs/%s would still lack IDs" % path for path, _ in after.lacking]
        faults += ["%s, line %d: `%s` would still be a reference by title and path" % (r.file, r.at + 1, r.text)
                   for r in after.references]
        if faults:
            raise Faults(faults)

    def fingerprint(self):
        whole = hashlib.sha256()
        for part in (self.inputs, self.texts):
            for path in sorted(part):
                whole.update(("%s\0%s\0" % (path, digest(part[path]))).encode("utf-8", "surrogateescape"))
            whole.update(b"\0")
        return whole.hexdigest()[:20]

    def content_of(self):
        """What is put into which file, without the line numbers: what the user approves."""
        return {file: [[p.words, p.id] for p in sorted(self.puts, key=lambda p: (p.at, p.column)) if p.file == file]
                for file in sorted(self.texts)}

    def plan(self):
        """The files in the order in which they are replaced: first the specifications whose headings get IDs, so that a
        file which only refers to them follows, and last those with a reference by title and path, by which the need still
        shows after a write that was cut off."""
        whys = {}
        for p in self.puts:
            whys.setdefault(p.file, set()).add(p.why)
        order = sorted(self.texts, key=lambda f: (0 if "heading" in whys[f] else 2 if "reference" in whys[f] else 1, f))
        return [(os.path.join(self.project.root, *f.split("/")), encode(self.texts[f])) for f in order]

    # ---- the summary

    def verdicts(self):
        """Each pending change with deltas: what validating it says before and after."""
        def judged(project, change):
            return None if project.without_ids() else [
                Problem("specs/%s: %s" % (cap, p), p.kind if isinstance(p, Problem) else "")
                for cap, o in project.carry_out(change).deltas.items() for p in o.problems]

        put, out = {p.id for p in self.puts if p.why in ("reference", "place")}, {}
        for change in self.project.pending():
            if not self.project.capabilities(change):
                continue
            before, after = judged(self.project, change), judged(self.prepared, change)
            unfinished = [p for p in after or () if p.kind in ("draft", "earlier")]
            if unfinished:
                text, new = "holds a draft that is not completed, or a delta in the earlier format, and is not judged", [
                    p for p in after if p not in unfinished and p not in (before or after)]
            elif after is None:
                text, new = "could not be judged before, and cannot be judged afterwards", []
            elif before is None:
                new = after
                text = "could not be judged before, and %s" % (
                    "does not fit. What is said here can have been so before: the cause is not established" if after else "fits")
            else:
                new = [p for p in after if p not in before]
                text = "fitted before, and fits" if not before and not after else "did not fit before, and fits" if not after else \
                    "did not fit before, and does not, for the same reasons" if not new else "is judged differently"
            out.setdefault(text, []).append((change, [
                p + ("\n(the conversion made this visible: the reference was there before, by title and path or in words)"
                     if before is not None and any("[%s]" % i in p or "'%s'" % i in p for i in put) else "") for p in new]))
        return out

    def links(self):
        """Markdown file -> number of inline links with an anchor into a specification whose headings get IDs."""
        targets = {os.path.normpath(os.path.join(self.project.specs, *path.split("/"))) for path, _ in self.assigned}
        out = {}
        for folder, folders, files in os.walk(self.project.root) if targets else ():
            folders[:] = sorted(f for f in folders if not f.startswith("."))
            for name in sorted(files):
                if not name.endswith(".md"):
                    continue
                path = os.path.join(folder, name)
                with open(path, encoding="utf-8", errors="replace") as f:
                    count = sum(1 for line in f for m in RE_LINK_TO_HEADING.finditer(line)
                                if os.path.normpath(os.path.join(folder, m.group(1).replace("%20", " "))) in targets)
                if count:
                    out[os.path.relpath(path, self.project.root).replace(os.sep, "/")] = count
        return out

    def show(self):
        print("WHY A CONVERSION IS NEEDED")
        for path, what in self.need.lacking:
            print("  specs/%s: %d heading(s) without an ID" % (path, len(what)))
        for file, count in sorted(collections.Counter(r.file for r in self.need.references).items()):
            print("  %s: %d reference(s) by title and path" % (file, count))
        if self.texts:
            print("\nFILES TO BE REPLACED, AND WHAT IS PUT INTO THEM. NOTHING ELSE IN THEM CHANGES")
        for file in sorted(self.texts):
            count = collections.Counter(p.why for p in self.puts if p.file == file)
            print("  %s: %s" % (file, ", ".join("%d %s" % (count[why], text) for why, text in (
                ("heading", "ID(s) at headings"), ("reference", "at references by title and path"), ("place", "at places settled by reading"),
                ("Before", "in a Before, as in the text it quotes")) if count[why])))
        settled = self.closed + self.accepted
        if settled:
            print("\nPLACES SETTLED BY READING")
        for p, meant in settled:
            print("  %s\n    | %s\n    gets behind `%s` the ID of %s" % (p.key, around(p.line, p.column), p.text, self.said(meant)))
        if self.left:
            print("\n%d place(s) stay as they are written." % len(self.left))
        if self.now_match:
            print("\nTHESE OPERATIONS DID NOT FIT BEFORE AND DO AFTERWARDS: THE ONLY DIFFERENCE WAS AN ID THEIR Before HELD ALREADY")
            for line in self.now_match:
                print("  " + line)
        verdicts = self.verdicts() if self.prepared else {}
        if verdicts:
            print("\nPENDING CHANGES, BEFORE AND AFTER")
        for text, changes in verdicts.items():
            print("  %s: %s" % (", ".join(name for name, _ in changes), text))
            for _, problems in changes:
                for p in problems:
                    show(p, "    - ")
        links = self.links() if self.prepared else {}
        if self.prepared and self.assigned:
            print("\nLINKS THAT MAY BE AFFECTED: %d in %d file(s)" % (sum(links.values()), len(links)))
            for file, count in links.items():
                print("  %s: %d" % (file, count))
            print("  Searched were the Markdown files of the project, without folders whose name begins with a dot, for inline links "
                  "with an\n  anchor into a specification whose headings get IDs. Not searched: links written in another form. Whether "
                  "a link still\n  reaches its heading is not established, and no such file is changed.")
        self.need.show_left()


def refused(faults):
    print("Not prepared. No file of the project was changed. %d problem(s):" % len(faults))
    for f in faults:
        show(f)
    return 1


def cmd_upgrade(project, args):
    if args.prepare and args.write or bool(args.write) != bool(args.prepared):
        raise HiveError("give --prepare FILE, or --write FILE with --prepared <the fingerprint that was printed>")
    path = args.prepare or args.write
    if not path:
        need = Need(project)
        if not need:
            return nothing_to_convert(need)
        print("CAN BE CONVERTED")
        need.show()
        need.show_left()
        print("\nNo file was changed. `upgrade --prepare FILE` prepares the conversion and lists the places that may be references.")
        return 0
    root = os.path.realpath(project.root)
    if os.path.realpath(path).startswith(root + os.sep):
        raise HiveError("the request file belongs outside the project: %s lies in it" % path)
    if args.write and not os.path.exists(path) and Need(project):
        raise HiveError("there is no request file %s; `upgrade --prepare` makes one" % path)
    request = Request(path)
    return (write_conversion if args.write else prepare_conversion)(Conversion(project.root, request, bool(args.write)), args)


def prepare_conversion(work, args):
    try:
        work.run()
    except Faults as error:
        return refused(error.faults)
    if not work.need:
        return nothing_to_convert(work.need)
    data, before = work.request.data, work.request.data["prepared"]
    data["files"] = {path: digest(text) for path, text in work.inputs.items()}
    if not work.open:
        data["prepared"] = work.content_of()
    work.request.save()
    if work.changed:
        print("CHANGED SINCE THE REQUEST FILE WAS WRITTEN")
        for line in work.changed:
            print("  " + line)
        print()
    work.show()
    if work.open:
        print("\nPLACES WITHOUT AN ANSWER: %d OF %d" % (len(work.open), len(data["places"])))
        for p in work.open:
            print("  %s  `%s`" % (p.key, p.text))
        print("\nNot prepared yet. No file of the project was changed. Answer each of these in %s, then run this again." % args.prepare)
        return 0
    if before is not None:
        print("\nThe files to be replaced and what is put into them are %s in the last preparation." % (
            "the same as" if before == data["prepared"] else "NOT the same as"))
    print("\nPrepared and verified. No file of the project was changed.\nFingerprint: %s" % work.fingerprint())
    return 0


def write_conversion(work, args):
    refused_ = "Not converted: %s. No file was changed."
    if not work.need:
        return nothing_to_convert(work.need)
    if work.changed:
        print(refused_ % "these are no longer what the conversion was prepared from")
        for line in work.changed:
            print("  " + line)
        print("`upgrade --prepare %s` prepares it again and keeps the answers to places whose line did not change." % args.write)
        return 1
    try:
        work.run()
    except Faults as error:
        return refused(error.faults)
    if work.open:
        return refused(["%s has no answer" % p.key for p in work.open])
    if work.fingerprint() != args.prepared:
        print(refused_ % "the request file gives another conversion than the one with the fingerprint '%s'" % args.prepared)
        return 1
    try:
        write_files(work.plan())
    except WriteFailed as error:
        print("Not converted: %s." % error)
        return 1
    print("CONVERTED")
    for file in sorted(work.texts):
        print(file)
        for p in sorted((p for p in work.puts if p.file == file), key=lambda p: (p.at, p.column)):
            print("  line %d: %s" % (p.at + 1, {
                "heading": "%s %s" % (p.meant, p.id), "Before": "%s in the Before of %s" % (p.id, p.meant),
                "reference": "`%s` refers to %s" % (p.words, p.meant),
                "place": "`%s` refers to %s, settled by reading" % (p.words, p.meant)}[p.why]))
    print("%d ID(s) put into %d file(s), %d of them at headings." % (
        len(work.puts), len(work.texts), sum(1 for p in work.puts if p.why == "heading")))
    if work.need.show_left():
        print("\nThe project is not up to date: what remains is listed here.")
    try:
        os.remove(work.request.path)
    except OSError as error:
        print("The request file was not removed: %s" % error)
    print("Nothing was committed.")
    return 0


def nothing_to_convert(need):
    left = bool(need.unresolved or need.earlier or need.staged)
    print("Nothing can be converted now, and the project is not up to date: what remains is listed here." if left else
          "Nothing is to be converted: no specification and no delta is in an earlier format.")
    need.show_left()
    print("No file was changed.")
    return 0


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
    by_title = {}
    for r in earlier_references(project)[0]:
        by_title.setdefault(r.file, []).append(r)
    if by_title:
        report["references_by_title_and_path"] = {
            file: {"references": len(found), "resolved": sum(1 for r in found if r.target)} for file, found in by_title.items()}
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
    if by_title:
        count = sum(map(len, by_title.values()))
        print("\nREFERENCES BY TITLE AND PATH, AS THEY WERE WRITTEN BEFORE ELEMENTS HAD IDS")
        for file, found in by_title.items():
            print("  %s: %d" % (file, len(found)))
        print("No check sees where these %d lead, and everything else goes on. `validate` without a change names each. Where the "
              "target\nis resolved, " % count + UPGRADE.replace("them", "it"))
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


def around(line, column):
    """The part of a line around a column, long enough to see how the words there are meant."""
    begin, end = max(0, column - 160), column + 100
    return ("..." if begin else "") + line[begin:end].strip() + ("..." if end < len(line) else "")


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
        for what, req, scn, lines, _ in spec.texts():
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
                for what, element, lines, _ in op.texts():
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

    p = sub.add_parser("overview", help="every specification with its title and its Purpose, or the names of the requirements "
                       "of selected ones")
    p.add_argument("change", nargs="?", help="show them with the deltas of this change and of its prerequisites carried out")
    group = p.add_mutually_exclusive_group()
    group.add_argument("--kind", choices=COLLECTIONS, help="one collection only")
    group.add_argument("--names", nargs="+", metavar="SPECIFICATION",
                       help="the names of the requirements of these specifications instead, by path, for example "
                       "specs/product/clubs/lifecycle.md; stands after the change")
    p.set_defaults(run=cmd_overview)

    p = sub.add_parser("project", help="print the specifications with the change carried out")
    p.add_argument("change")
    p.add_argument("capability", nargs="?", metavar="specification",
                   help="path of one specification, for example specs/product/clubs/lifecycle.md, also of one the change "
                   "has no delta for: that is printed as the prerequisites of the change leave it")
    p.add_argument("--base", action="store_true", help="print what the delta is validated against instead")
    p.set_defaults(run=cmd_project)

    p = sub.add_parser("consolidate", help="carry the deltas of a change out on the living specifications")
    p.add_argument("change")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--keep", action="store_true",
                   help="keep, outside the project, what the specifications held, so that this consolidation can be put back")
    p.add_argument("--put-back", metavar="FOLDER",
                   help="put specs/ back from the folder --keep reported, when it still is as that consolidation left it")
    p.set_defaults(run=cmd_consolidate)

    p = sub.add_parser("related", help="places in the other changes that name what a change alters, or the references of an ID")
    p.add_argument("change", nargs="?", metavar="change|ID")
    p.add_argument("--term", action="append", default=[],
                   help="further text to search for: a word of the domain, a state, a file of the code; repeatable")
    p.set_defaults(run=cmd_related)

    p = sub.add_parser("withdraw", help="remove from specs/ the written part of a migration unit that was interrupted")
    p.add_argument("unit", help="the staging directory, .<name>.hive-migrate")
    p.set_defaults(run=cmd_withdraw)

    p = sub.add_parser("upgrade", help="what is in an earlier format; with --prepare and --write, its conversion")
    p.add_argument("--prepare", metavar="FILE", help="prepare and verify the conversion; FILE, outside the project, holds the "
                   "places that may be references and takes the answers to them")
    p.add_argument("--write", metavar="FILE", help="write the conversion that was prepared with FILE")
    p.add_argument("--prepared", metavar="FINGERPRINT", help="with --write: the fingerprint of the conversion that was approved")
    p.set_defaults(run=cmd_upgrade)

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
