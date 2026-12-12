#!/usr/bin/env python3
"""Hive specification tooling.

Deterministic operations on a project's Hive artifacts:

  status [change]            facts read from ideas/ and changes/; changes nothing
  validate <change>          does each delta fit the specification it targets?
  project <change> [cap]     the specifications as they stand with the change carried out
  consolidate <change>       carry the deltas out on the living specifications
  related [change] [--term]  places in the other changes that name what a change alters

The format is defined in docs/specification-format.md, which stays the authority.
Run from the root of the project, or pass --root. Needs Python 3.8+, nothing else.

The tool reports facts and carries out operations. It does not judge whether a
change is ready, complete or correct, and it never touches a change folder.
"""

import argparse
import copy
import json
import os
import re
import sys
import tempfile

RE_HEADING = re.compile(r"^(#{1,6}) +(.*?)\s*$")
RE_REQ = re.compile(r"^Requirement:\s*(.+)$")
RE_SCN = re.compile(r"^(?:(ADDED|MODIFIED|RENAMED|REMOVED) )?Scenario:\s*(.+)$")
RE_TO = re.compile(r"^\*\*To\*\*:\s*(.+?)\s*$")
RE_REASON = re.compile(r"^\*\*Reason\*\*:\s*(.+?)\s*$")
RE_NORMATIVE = re.compile(r"\b(SHALL|MUST)\b")
RE_TASK = re.compile(r"^- \[([ xX])\] (.*)$")
RE_FENCE = re.compile(r"^\s*(```|~~~)")
DELTA_SECTIONS = (
    "Purpose", "MODIFIED Purpose", "ADDED Requirements", "MODIFIED Requirements",
    "RENAMED Requirements", "REMOVED Requirements", "REMOVED Capability",
)


class HiveError(Exception):
    """A problem that stops the command, as opposed to a finding it reports."""


# ---------------------------------------------------------------- text helpers

def to_lines(text):
    lines = text.splitlines(keepends=True)
    if lines and not lines[-1].endswith("\n"):
        lines[-1] += "\n"
    return lines


def heading_levels(lines):
    """Level of each line as a heading (0 if none). Fenced code is not a heading."""
    levels, fenced = [], False
    for line in lines:
        if RE_FENCE.match(line):
            fenced = not fenced
            levels.append(0)
            continue
        m = None if fenced else RE_HEADING.match(line)
        levels.append(len(m.group(1)) if m else 0)
    return levels


def split_at(lines, level):
    """Split into the lines before the first heading of `level`, and (heading, body) pairs."""
    levels = heading_levels(lines)
    pre, parts, current = [], [], None
    for line, lvl in zip(lines, levels):
        if lvl == level:
            current = (line, [])
            parts.append(current)
        elif current is None:
            pre.append(line)
        else:
            current[1].append(line)
    return pre, parts


def heading_text(line):
    return RE_HEADING.match(line).group(2)


def block(lines):
    """A body with no blank lines at its edges, followed by exactly one blank line."""
    lines = list(lines)
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines + ["\n"]


def end_with_blank(lines):
    if lines and lines[-1].strip():
        lines.append("\n")


def field(lines, pattern):
    for line in lines:
        m = pattern.match(line.strip())
        if m:
            return m.group(1)
    return None


def duplicates(names):
    seen, dup = set(), []
    for n in names:
        if n in seen and n not in dup:
            dup.append(n)
        seen.add(n)
    return dup


def bullets(lines):
    return [l for l in lines if l.startswith("- ") or l.startswith("* ")]


# ------------------------------------------------------------ living specification

class Scenario:
    def __init__(self, name, head, body):
        self.name, self.head, self.body = name, head, body


class Requirement:
    def __init__(self, name, head, statement, scenarios):
        self.name, self.head, self.statement, self.scenarios = name, head, statement, scenarios

    def scenario(self, name):
        for s in self.scenarios:
            if s.name == name:
                return s
        return None

    def lines(self):
        out = [self.head] + self.statement
        for s in self.scenarios:
            out += [s.head] + s.body
        return out


class Spec:
    """A living specification. Text that no operation touches is kept as it is."""

    def __init__(self):
        self.pre = []          # lines before the first section, the title among them
        self.sections = []     # dicts: head, name, body | (intro, reqs)
        self.problems = []

    @property
    def title(self):
        for line in self.pre:
            m = RE_HEADING.match(line)
            if m and len(m.group(1)) == 1:
                return m.group(2)
        return None

    def section(self, name):
        for s in self.sections:
            if s["name"] == name:
                return s
        return None

    @property
    def reqs(self):
        s = self.section("Requirements")
        return s["reqs"] if s else []

    def requirement(self, name):
        for r in self.reqs:
            if r.name == name:
                return r
        return None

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
        return "".join(out).rstrip("\n") + "\n"


def parse_requirements(body, problems, plain_scenarios=True):
    """Requirements of a living specification, or of `## ADDED Requirements`."""
    intro, parts = split_at(body, 3)
    reqs = []
    for head, rbody in parts:
        m = RE_REQ.match(heading_text(head))
        if not m:
            problems.append("unexpected heading '%s' among the requirements" % head.strip())
            continue
        statement, scns = split_at(rbody, 4)
        scenarios = []
        for shead, sbody in scns:
            sm = RE_SCN.match(heading_text(shead))
            if not sm or (plain_scenarios and sm.group(1)):
                problems.append("requirement '%s': unexpected heading '%s'" % (m.group(1), shead.strip()))
                continue
            scenarios.append(Scenario(sm.group(2), shead, sbody))
        reqs.append(Requirement(m.group(1), head, statement, scenarios))
    return intro, reqs


def parse_living(text):
    spec = Spec()
    spec.pre, parts = split_at(to_lines(text), 2)
    for head, body in parts:
        name = heading_text(head)
        if name == "Requirements":
            intro, reqs = parse_requirements(body, spec.problems)
            spec.sections.append({"head": head, "name": name, "intro": intro, "reqs": reqs})
        else:
            spec.sections.append({"head": head, "name": name, "body": body})
    for d in duplicates([r.name for r in spec.reqs]):
        spec.problems.append("requirement '%s' exists more than once" % d)
    for r in spec.reqs:
        for d in duplicates([s.name for s in r.scenarios]):
            spec.problems.append("requirement '%s': scenario '%s' exists more than once" % (r.name, d))
    return spec


# ------------------------------------------------------------- delta specification

class Delta:
    def __init__(self):
        self.title = None
        self.purpose = None            # plain `## Purpose`: a new capability
        self.modified_purpose = None
        self.added = []                # Requirement
        self.modified = []             # (name, statement lines, [(operation, name, body)])
        self.renamed = []              # (old, new)
        self.removed = []              # (name, reason)
        self.removed_capability = None  # (reason,) when the section is present
        self.problems = []

    def has_operations(self):
        return bool(self.added or self.modified or self.renamed or self.removed
                    or self.modified_purpose is not None or self.removed_capability)


def parse_delta(text):
    d = Delta()
    pre, parts = split_at(to_lines(text), 2)
    for line in pre:
        m = RE_HEADING.match(line)
        if m and len(m.group(1)) == 1:
            d.title = m.group(2)
    for dup in duplicates([heading_text(h) for h, _ in parts]):
        d.problems.append("section '## %s' appears more than once" % dup)
    for head, body in parts:
        name = heading_text(head)
        if name == "Purpose":
            d.purpose = body
        elif name == "MODIFIED Purpose":
            d.modified_purpose = body
        elif name == "ADDED Requirements":
            _, reqs = parse_requirements(body, d.problems)
            d.added += reqs
        elif name == "MODIFIED Requirements":
            _, reqs = parse_requirements(body, d.problems, plain_scenarios=False)
            for r in reqs:
                ops = []
                for s in r.scenarios:
                    op = RE_SCN.match(heading_text(s.head)).group(1)
                    if not op:
                        d.problems.append(
                            "modified requirement '%s': scenario '%s' carries no operation "
                            "(ADDED, MODIFIED, RENAMED or REMOVED)" % (r.name, s.name))
                        continue
                    ops.append((op, s.name, s.body))
                d.modified.append((r.name, r.statement, ops))
        elif name in ("RENAMED Requirements", "REMOVED Requirements"):
            _, items = split_at(body, 3)
            for ihead, ibody in items:
                m = RE_REQ.match(heading_text(ihead))
                if not m:
                    d.problems.append("unexpected heading '%s' in '## %s'" % (ihead.strip(), name))
                    continue
                if name.startswith("RENAMED"):
                    to = field(ibody, RE_TO)
                    if not to:
                        d.problems.append("renamed requirement '%s' has no '**To**:' line" % m.group(1))
                    d.renamed.append((m.group(1), to))
                else:
                    reason = field(ibody, RE_REASON)
                    if not reason:
                        d.problems.append("removed requirement '%s' has no '**Reason**:' line" % m.group(1))
                    d.removed.append((m.group(1), reason))
        elif name == "REMOVED Capability":
            reason = field(body, RE_REASON)
            if not reason:
                d.problems.append("'## REMOVED Capability' has no '**Reason**:' line")
            d.removed_capability = (reason,)
        else:
            d.problems.append("unknown section '## %s'" % name)
    return d


def check_requirement(req, problems, what):
    if not RE_NORMATIVE.search("".join(req.statement)):
        problems.append("%s '%s' has no normative statement with SHALL or MUST" % (what, req.name))
    if not req.scenarios:
        problems.append("%s '%s' has no scenario" % (what, req.name))


def apply_delta(base, delta):
    """Carry a delta out on a specification (None: the capability does not exist yet).

    Returns (result, problems). The result is a Spec, or None when the capability is
    removed. With problems, the result is not to be used.
    """
    problems = list(delta.problems)

    if base is None:
        if not delta.title:
            problems.append("a delta for a new capability starts with a title '# <Capability>'")
        if delta.purpose is None:
            problems.append("a delta for a new capability has a plain '## Purpose'")
        if delta.modified or delta.renamed or delta.removed or delta.removed_capability \
                or delta.modified_purpose is not None:
            problems.append("the capability does not exist yet: only '## ADDED Requirements' is possible")
        if not delta.added:
            problems.append("a new capability needs at least one requirement")
        for r in delta.added:
            check_requirement(r, problems, "added requirement")
        for dup in duplicates([r.name for r in delta.added]):
            problems.append("two requirements would be named '%s'" % dup)
        if problems:
            return None, problems
        out = ["# %s\n" % delta.title, "\n", "## Purpose\n"] + block(delta.purpose) + ["## Requirements\n", "\n"]
        for r in delta.added:
            out += [r.head] + block(r.statement)
            for s in r.scenarios:
                out += [s.head] + block(s.body)
        return parse_living("".join(out)), problems

    problems += ["living specification: " + p for p in base.problems]
    spec = copy.deepcopy(base)
    names = [r.name for r in spec.reqs]
    by_name = {r.name: r for r in spec.reqs}   # operations name requirements as they are now

    if delta.purpose is not None:
        problems.append("a plain '## Purpose' is not allowed in a delta for an existing capability; "
                        "use '## MODIFIED Purpose'")
    if delta.title and delta.title != spec.title:
        problems.append("a delta does not change the title of an existing capability "
                        "('%s' instead of '%s')" % (delta.title, spec.title))

    removed = [n for n, _ in delta.removed]
    renamed = [n for n, _ in delta.renamed]
    modified = [n for n, _, _ in delta.modified]
    for label, group in (("removed", removed), ("renamed", renamed), ("modified", modified)):
        for dup in duplicates(group):
            problems.append("requirement '%s' is %s more than once" % (dup, label))
        for n in group:
            if n not in names:
                problems.append("%s requirement '%s' does not exist in the specification" % (label, n))

    if delta.removed_capability:
        if delta.added or delta.modified or delta.renamed or delta.modified_purpose is not None:
            problems.append("a delta that removes the capability holds no other operations")
        for n in names:
            if n not in removed:
                problems.append("capability removal does not list requirement '%s'" % n)
        extra = [s["name"] for s in spec.sections if s["name"] not in ("Purpose", "Requirements")]
        if extra:
            problems.append("the specification holds content the delta does not account for: "
                            + ", ".join("'## %s'" % e for e in extra))
        return None, problems

    for n in removed:
        if n in modified or n in renamed:
            problems.append("requirement '%s' is removed and also modified or renamed" % n)

    touched = []
    for name, statement, ops in delta.modified:
        req = by_name.get(name)
        if req is None:
            continue
        touched.append(req)
        if any(l.strip() for l in statement):
            req.statement = block(statement)
        existing = [s.name for s in req.scenarios]
        by_op = {}
        for op, sname, _ in ops:
            by_op.setdefault(op, []).append(sname)
        for op in ("MODIFIED", "RENAMED", "REMOVED"):
            for dup in duplicates(by_op.get(op, [])):
                problems.append("requirement '%s': scenario '%s' is %s more than once" % (name, dup, op))
            for sname in by_op.get(op, []):
                if sname not in existing:
                    problems.append("requirement '%s': %s scenario '%s' does not exist"
                                    % (name, op.lower(), sname))
        for sname in by_op.get("REMOVED", []):
            if sname in by_op.get("MODIFIED", []) or sname in by_op.get("RENAMED", []):
                problems.append("requirement '%s': scenario '%s' is removed and also modified or renamed"
                                % (name, sname))
        targets = {s.name: s for s in req.scenarios}   # operations name scenarios as they are now
        for op, sname, body in ops:
            scn = targets.get(sname)
            if op == "MODIFIED" and scn:
                scn.body = block(body)
            elif op == "RENAMED" and scn:
                to = field(body, RE_TO)
                if not to:
                    problems.append("requirement '%s': renamed scenario '%s' has no '**To**:' line" % (name, sname))
                else:
                    scn.name, scn.head = to, "#### Scenario: %s\n" % to
            elif op == "REMOVED" and scn:
                if not field(body, RE_REASON):
                    problems.append("requirement '%s': removed scenario '%s' has no '**Reason**:' line"
                                    % (name, sname))
                req.scenarios.remove(scn)
        for op, sname, body in ops:
            if op == "ADDED":
                end_with_blank(req.scenarios[-1].body if req.scenarios else req.statement)
                req.scenarios.append(Scenario(sname, "#### Scenario: %s\n" % sname, block(body)))
        for dup in duplicates([s.name for s in req.scenarios]):
            problems.append("requirement '%s': two scenarios would be named '%s'" % (name, dup))

    for old, new in delta.renamed:
        req = by_name.get(old)
        if req and new:
            req.name, req.head = new, "### Requirement: %s\n" % new

    section = spec.section("Requirements")
    if section:
        gone = [by_name[n] for n in removed if n in by_name]
        section["reqs"] = [r for r in section["reqs"] if not any(r is g for g in gone)]

    if delta.added:
        if section is None:
            if spec.sections:
                last = spec.sections[-1]
                end_with_blank(last["body"] if "body" in last else last["intro"])
            section = {"head": "## Requirements\n", "name": "Requirements", "intro": ["\n"], "reqs": []}
            spec.sections.append(section)
        for r in delta.added:
            check_requirement(r, problems, "added requirement")
            if section["reqs"]:
                last = section["reqs"][-1]
                end_with_blank(last.scenarios[-1].body if last.scenarios else last.statement)
            else:
                end_with_blank(section["intro"])
            new = Requirement(r.name, r.head, block(r.statement),
                              [Scenario(s.name, s.head, block(s.body)) for s in r.scenarios])
            section["reqs"].append(new)

    for req in touched:
        if any(req is r for r in spec.reqs):
            check_requirement(req, problems, "requirement")
    for dup in duplicates([r.name for r in spec.reqs]):
        if ("requirement '%s' exists more than once" % dup) not in base.problems:
            problems.append("two requirements would be named '%s'" % dup)
    if names and not spec.reqs:
        problems.append("the delta removes the last requirement of the capability without '## REMOVED Capability'")

    if delta.modified_purpose is not None:
        purpose = spec.section("Purpose")
        if purpose is None:
            problems.append("'## MODIFIED Purpose': the specification has no '## Purpose'")
        else:
            purpose["body"] = block(delta.modified_purpose)

    return spec, problems


# -------------------------------------------------------------------- the project

class Project:
    def __init__(self, root):
        self.root = os.path.abspath(root)
        self.specs = os.path.join(self.root, "specs")
        self.changes = os.path.join(self.root, "changes")
        self.ideas = os.path.join(self.root, "ideas")

    def read(self, path):
        with open(path, encoding="utf-8") as f:
            return f.read()

    def folders(self, base):
        if not os.path.isdir(base):
            return []
        return sorted(n for n in os.listdir(base)
                      if os.path.isdir(os.path.join(base, n)) and not n.startswith("."))

    def change_dir(self, change):
        path = os.path.join(self.changes, change)
        if not os.path.isdir(path):
            raise HiveError("there is no change '%s' in changes/" % change)
        return path

    def capabilities(self, change):
        """Capability files a change has a delta for, as paths relative to specs/."""
        base = os.path.join(self.changes, change, "specs")
        found = []
        for folder, _, files in os.walk(base):
            for name in files:
                if name.endswith(".md"):
                    found.append(os.path.relpath(os.path.join(folder, name), base).replace(os.sep, "/"))
        return sorted(found)

    def delta(self, change, cap):
        return parse_delta(self.read(os.path.join(self.changes, change, "specs", cap)))

    def living(self, cap):
        path = os.path.join(self.specs, cap)
        return parse_living(self.read(path)) if os.path.isfile(path) else None

    def depends_on(self, change):
        path = os.path.join(self.changes, change, "idea.md")
        if not os.path.isfile(path):
            return []
        body = sections(self.read(path)).get("Depends on", [])
        return [b[2:].split(":", 1)[0].strip().strip("`") for b in bullets(body)]

    def prerequisites(self, change):
        """Every declared prerequisite, each after its own prerequisites.

        Returns (order, problems). With problems there is no projected state.
        """
        order, problems, path = [], [], []

        def visit(name):
            if name in path:
                problems.append("the dependencies form a cycle: " + " -> ".join(path[path.index(name):] + [name]))
                return
            if name in order:
                return
            path.append(name)
            for dep in self.depends_on(name):
                if not os.path.isdir(os.path.join(self.changes, dep)):
                    problems.append("'%s' depends on '%s', which is not in changes/" % (name, dep))
                    continue
                visit(dep)
            path.pop()
            order.append(name)

        visit(change)
        return order[:-1], problems

    def base_state(self, change, cap, living_only=False):
        """What a delta of `change` is validated against. Returns (Spec or None, problems)."""
        spec = self.living(cap)
        if living_only:
            return spec, []
        order, problems = self.prerequisites(change)
        if problems:
            return None, ["no projected state: " + p for p in problems]
        for pre in order:
            if cap not in self.capabilities(pre):
                continue
            spec, found = apply_delta(spec, self.delta(pre, cap))
            if found:
                return None, ["no projected state: the delta of prerequisite '%s' does not fit (%s)"
                              % (pre, "; ".join(found))]
        return spec, []

    def carry_out(self, change, living_only=False):
        """For each capability of the change: (base, result, problems, removed)."""
        out = {}
        for cap in self.capabilities(change):
            base, problems = self.base_state(change, cap, living_only)
            result, removed = None, False
            if not problems:
                delta = self.delta(change, cap)
                result, problems = apply_delta(base, delta)
                removed = bool(delta.removed_capability)
            out[cap] = (base, result, problems, removed)
        return out


def unprojected(problems):
    return all(p.startswith("no projected state") for p in problems)


def sections(text):
    _, parts = split_at(to_lines(text), 2)
    return {heading_text(h): body for h, body in parts}


# ---------------------------------------------------------------------- commands

def cmd_validate(project, args):
    project.change_dir(args.change)
    results = project.carry_out(args.change, living_only=args.living)
    against = "the living specifications" if args.living else "the projected state"
    if not results:
        print("%s has no delta specifications." % args.change)
        return 0
    failed = 0
    for cap, (_, _, problems, _) in results.items():
        if problems:
            failed += 1
            print("specs/%s: %s" % (cap, "cannot be validated" if unprojected(problems)
                                    else "does not fit " + against))
            for p in problems:
                print("  - " + p)
        else:
            print("specs/%s: fits %s" % (cap, against))
    return 1 if failed else 0


def cmd_project(project, args):
    project.change_dir(args.change)
    results = project.carry_out(args.change)
    caps = [args.capability] if args.capability else sorted(results)
    status = 0
    for cap in caps:
        if cap not in results:
            raise HiveError("%s has no delta for specs/%s" % (args.change, cap))
        base, result, problems, removed = results[cap]
        print("===== specs/%s (%s) =====" % (cap, "before the change" if args.base else "with the change carried out"))
        if problems:
            status = 1
            print("no projected state:")
            for p in problems:
                print("  - " + p)
        elif args.base:
            print(base.render() if base else "(the capability does not exist yet)\n", end="")
        elif removed:
            print("(the capability is removed)")
        else:
            print(result.render(), end="")
    return status


def cmd_consolidate(project, args):
    project.change_dir(args.change)
    deps = project.depends_on(args.change)
    if deps:
        print("Not consolidated: %s still depends on %s. Prerequisites are consolidated first."
              % (args.change, ", ".join(deps)))
        return 1
    results = project.carry_out(args.change, living_only=True)
    if any(problems for _, _, problems, _ in results.values()):
        print("Not consolidated: a delta does not fit the living specifications. Nothing was changed.")
        for cap, (_, _, problems, _) in results.items():
            for p in problems:
                print("  - specs/%s: %s" % (cap, p))
        return 1

    plan = []   # (path, new text or None for deletion, what)
    for cap, (base, result, _, removed) in results.items():
        path = os.path.join(project.specs, cap)
        if removed:
            plan.append((path, None, "deleted"))
        else:
            plan.append((path, result.render(), "created" if base is None else "changed"))
    if not plan:
        print("%s has no delta specifications; the living specifications stay as they are." % args.change)
        return 0
    if args.dry_run:
        for path, _, what in plan:
            print("would be %s: %s" % (what, os.path.relpath(path, project.root)))
        return 0

    originals, created_dirs = {}, []
    try:
        for path, text, _ in plan:
            originals[path] = project.read(path) if os.path.isfile(path) else None
            if text is None:
                os.remove(path)
                continue
            folder = os.path.dirname(path)
            while not os.path.isdir(folder):
                missing = folder
                while not os.path.isdir(os.path.dirname(missing)):
                    missing = os.path.dirname(missing)
                os.mkdir(missing)
                created_dirs.append(missing)
            fd, tmp = tempfile.mkstemp(dir=folder, prefix=".hive-", suffix=".tmp")
            with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            os.replace(tmp, path)
        for path, text, _ in plan:
            if text is None and os.path.exists(path):
                raise HiveError("%s is still there" % path)
            if text is not None and project.read(path) != text:
                raise HiveError("%s does not hold what was written" % path)
    except Exception as error:   # put everything back, then report
        for path, text in originals.items():
            if text is None:
                if os.path.exists(path):
                    os.remove(path)
            else:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(text)
        for folder in reversed(created_dirs):
            if os.path.isdir(folder) and not os.listdir(folder):
                os.rmdir(folder)
        print("Not consolidated: %s. The living specifications were put back as they were." % error)
        return 1

    for path, _, what in plan:
        print("%s: %s" % (what, os.path.relpath(path, project.root)))
    print("The change folder and the other changes were not touched.")
    return 0


def open_questions(body):
    """State of an `Open Questions` section: absent, empty, none, or the number of questions."""
    if body is None:
        return "absent"
    content = [l for l in body if l.strip()]
    if not content:
        return "empty"
    if len(content) == 1 and content[0].strip() == "None":
        return "none"
    return len(bullets(body)) or len(content)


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


def describe(project, base, name, pending):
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

    info["depends_on"] = project.depends_on(name)
    info["needed_by"] = [c for c in pending if name in project.depends_on(c)]
    _, problems = project.prerequisites(name)
    info["dependency_problems"] = problems
    info["deltas"] = {}
    for cap, (_, _, found, _) in project.carry_out(name).items():
        info["deltas"][cap] = {
            "problems": found,
            "also_changed_by": [c for c in pending if c != name and cap in project.capabilities(c)]}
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
        state = "fits" if not d["problems"] else \
            "cannot be validated" if unprojected(d["problems"]) else "does not fit"
        line = "  delta      specs/%s: %s" % (cap, state)
        if d["also_changed_by"]:
            line += "; also changed by " + ", ".join(d["also_changed_by"])
        print(line)
        for p in d["problems"]:
            print("               - " + p)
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
    pending = project.folders(project.changes)
    if args.change:
        project.change_dir(args.change)
        report = {"changes": [describe(project, project.changes, args.change, pending)]}
    else:
        report = {
            "ideas": [describe(project, project.ideas, n, None) for n in project.folders(project.ideas)],
            "changes": [describe(project, project.changes, n, pending) for n in pending],
            "activities_without_folder": sorted(
                f for f in (os.listdir(project.changes) if os.path.isdir(project.changes) else [])
                if f.endswith(".log.md") and os.path.isfile(os.path.join(project.changes, f)))}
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
    print("\nThese are facts read from the files. Whether a change is ready for an activity is not judged here.")
    return 0


def touched(delta):
    """Names of the requirements and scenarios a delta adds, changes, renames or removes."""
    reqs = [r.name for r in delta.added] + [name for name, _, _ in delta.modified]
    reqs += [n for pair in delta.renamed for n in pair] + [name for name, _ in delta.removed]
    scenarios = [s.name for r in delta.added for s in r.scenarios]
    for _, _, ops in delta.modified:
        for _, name, body in ops:
            scenarios.append(name)
            scenarios += [m.group(1) for m in (RE_TO.match(line) for line in body) if m]
    unique = lambda names: list(dict.fromkeys(names))
    return unique(reqs), unique(scenarios)


def cmd_related(project, args):
    """Candidates for the look at other pending changes. Reports places to read, judges no effect."""
    change = args.change
    if not change and not args.term:
        raise HiveError("name a change, or give at least one --term")
    subjects, own = [], {}                       # (label, text searched for); capability -> requirement names
    if change:
        project.change_dir(change)
        for cap in project.capabilities(change):
            reqs, scenarios = touched(project.delta(change, cap))
            own[cap] = reqs
            subjects.append(("capability %s" % cap, cap))
            subjects += [("requirement '%s'" % n, n) for n in reqs]
            subjects += [("scenario '%s'" % n, n) for n in scenarios]
    subjects += [("term '%s'" % term, term) for term in args.term if term.strip()]
    subjects = list(dict.fromkeys(subjects))

    print("Searched for:")
    for label, _ in subjects:
        print("  " + label)
    if change and not own and not args.term:
        print("  nothing: %s has no delta specifications. Name what it alters with --term." % change)

    related, unrelated = [], []
    for other in project.folders(project.changes):
        if other == change:
            continue
        lines = []
        if change and change in project.depends_on(other):
            lines.append("depends on %s" % change)
        if change and other in project.depends_on(change):
            lines.append("is a prerequisite of %s" % change)
        base = os.path.join(project.changes, other)
        files = [n for n in ("idea.md", "design.md", "tasks.md") if os.path.isfile(os.path.join(base, n))]
        caps = project.capabilities(other)
        for cap in caps:
            if cap in own:
                both = [n for n in touched(project.delta(other, cap))[0] if n in own[cap]]
                lines.append("specs/%s: a delta for the same capability%s" % (
                    cap, "; both change " + ", ".join("requirement '%s'" % n for n in both) if both else ""))
        for name in files + ["specs/" + cap for cap in caps]:
            same = name.startswith("specs/") and name[len("specs/"):] in own
            for number, line in enumerate(to_lines(project.read(os.path.join(base, name))), 1):
                low = line.lower()
                hits = [label for label, text in subjects
                        if text.lower() in low and not (same and not label.startswith("term "))]
                if hits:
                    shown = line.strip()
                    lines.append("%s:%d  %s  | %s" % (name, number, "; ".join(hits),
                                                     shown if len(shown) <= 110 else shown[:107] + "..."))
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
    print("\nThese are places to read, not effects. A change that relies on the altered behavior without "
          "naming it\nis not found: search again with its words (--term).")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="hive.py", description="Hive specification tooling")
    parser.add_argument("--root", default=".", help="root of the project (default: the current directory)")
    sub = parser.add_subparsers(dest="command")
    sub.required = True

    p = sub.add_parser("status", help="facts read from ideas/ and changes/")
    p.add_argument("change", nargs="?")
    p.add_argument("--json", action="store_true")
    p.set_defaults(run=cmd_status)

    p = sub.add_parser("validate", help="check that each delta of a change fits")
    p.add_argument("change")
    p.add_argument("--living", action="store_true",
                   help="against the living specifications only, as at consolidation")
    p.set_defaults(run=cmd_validate)

    p = sub.add_parser("project", help="print the specifications with the change carried out")
    p.add_argument("change")
    p.add_argument("capability", nargs="?", help="path below specs/, for example clubs/lifecycle.md")
    p.add_argument("--base", action="store_true", help="print what the delta is validated against instead")
    p.set_defaults(run=cmd_project)

    p = sub.add_parser("consolidate", help="carry the deltas of a change out on the living specifications")
    p.add_argument("change")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(run=cmd_consolidate)

    p = sub.add_parser("related", help="places in the other changes that name what a change alters")
    p.add_argument("change", nargs="?")
    p.add_argument("--term", action="append", default=[],
                   help="further text to search for: a word of the domain, a state, a file of the code; repeatable")
    p.set_defaults(run=cmd_related)

    args = parser.parse_args(argv)
    try:
        return args.run(Project(args.root), args)
    except HiveError as error:
        print("error: %s" % error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
