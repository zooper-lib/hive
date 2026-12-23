"""Tests of plugin/scripts/hive.py. Run: python3 -m unittest discover tests/tooling

Each class names the requirement of specs/tooling/specification-tooling.md it shows.
"""

import contextlib
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "..", "plugin", "scripts", "hive.py")
FORMAT = os.path.join(HERE, "..", "..", "plugin", "docs", "specification-format.md")
spec = importlib.util.spec_from_file_location("hive", SCRIPT)
hive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hive)

CAP = "clubs/lifecycle.md"
OTHER = "other.md"


def ident(kind, n):
    return "%s-%012d" % (kind, n)


def example(name):
    """An example of the format document, taken from the document itself."""
    with open(FORMAT, encoding="utf-8") as f:
        found = re.findall(r"<!-- example: %s -->\n```markdown\n(.*?)```\n" % name, f.read(), re.S)
    assert len(found) == 1, "%d examples '%s'" % (len(found), name)
    return found[0]


def numbered(text):
    """The same text with IDs that count up, for tests that name them."""
    counts = {}

    def number(m):
        counts[m.group(1)] = counts.get(m.group(1), 0) + 1
        return "[%s]" % ident(m.group(1), counts[m.group(1)])
    return re.sub(r"\[(SPEC|REQ|SCN)-[0-9A-Z]{12}\]", number, text)


LIVING = numbered(example("living"))

OTHER_SPEC = """# Other [SPEC-000000000009]

## Purpose
Something else.

## Requirements

### Requirement: Rule [REQ-000000000009]
The system SHALL do x.

#### Scenario: Case [SCN-000000000009]
- **WHEN** x
- **THEN** y
"""

HEAD = "# Club lifecycle [SPEC-000000000001]\n\n"
STEPS = "- **WHEN** x\n- **THEN** y\n"
STATEMENT = "The system SHALL allow an owner of a club to delete it at any time.\n"
DELETION = "### Requirement: Club deletion [REQ-000000000002]\n\n"

# A draft with every row of the table of operations that an existing specification takes at once.
DRAFT = """## RENAMED Specification
**After:** Clubs and their life

## MODIFIED Purpose
**After:**
What happens to a club.

## ADDED Requirements

### Requirement: Club restoration
The system SHALL allow an owner of a club to restore it from the archive.

**Rationale:** Archiving by mistake happens.

#### Scenario: Owner restores an archived club
- **WHEN** an owner of the club restores an `Archived` club
- **THEN** the club transitions to `Active`

## MODIFIED Requirements

### Requirement: Club archiving

#### ADDED Rationale
**After:** Seasons end.

#### RENAMED Scenario: Owner archives an active club
**After:** Active club is archived

#### MODIFIED Scenario: Owner archives an active club
**After:**
- **WHEN** an owner archives an `Active` club
- **THEN** it is `Archived`

#### ADDED Scenario: Archived club
- **WHEN** the club is archived already
- **THEN** nothing happens

### Requirement: Club deletion
**After:**
The system SHALL allow an owner of a club to delete it only while it is archived.

#### MODIFIED Rationale
**After:** Deleting cannot be undone.

## RENAMED Requirements

### Requirement: Club deletion
**After:** Club removal
"""

RESTORATION = """# Club lifecycle [SPEC-000000000001]

## ADDED Requirements

### Requirement: Club restoration [DELTA-000000000101]
**Creates:** REQ-000000000101

The system SHALL allow an owner of a club to restore it from the archive.

#### Scenario: Owner restores an archived club [SCN-000000000101]
- **WHEN** an owner of the club restores an `Archived` club
- **THEN** the club transitions to `Active`
"""

RESTORED = LIVING + """
### Requirement: Club restoration [REQ-000000000101]
The system SHALL allow an owner of a club to restore it from the archive.

#### Scenario: Owner restores an archived club [SCN-000000000101]
- **WHEN** an owner of the club restores an `Archived` club
- **THEN** the club transitions to `Active`
"""


def quote(text):
    return "".join("> %s\n" % l if l else ">\n" for l in text.rstrip("\n").split("\n"))


def op(heading, n, target=None, creates=None, depends=None, before=None, after=None, reason=None, body=None):
    """A completed operation, written out as the format says and not by the script."""
    out = "%s [%s]\n" % (heading, ident("DELTA", n))
    out += "**Creates:** %s\n" % creates if creates else "**Target:** %s\n" % target if target else ""
    out += "**Depends on:** %s\n" % depends if depends else ""
    out += "\n**Before:**\n" + quote(before) if before is not None else ""
    out += "\n**After:**\n%s\n" % after.rstrip("\n") if after is not None else ""
    out += "\n**Reason:** %s\n" % reason if reason is not None else ""
    return out + ("\n" + body.rstrip("\n") + "\n" if body is not None else "") + "\n"


def modified(*nested):
    return "## MODIFIED Requirements\n\n" + "".join(nested)


REQ1, REQ2, SCN1, SCN2, SPEC1 = (ident("REQ", 1), ident("REQ", 2), ident("SCN", 1), ident("SCN", 2), ident("SPEC", 1))


def restate(n=1, before=STATEMENT, after="The system SHALL allow an owner to delete an archived club.", **more):
    """The statement of `Club deletion` changed."""
    return op("### Requirement: Club deletion", n, REQ2, before=before, after=after, **more)


def new_spec(number, title="Fees", text="The system SHALL charge a fee.", extra=""):
    return ("# %s [%s]\n**Creates:** %s\n\n## Purpose\nWhat it is about.\n\n## ADDED Requirements\n\n"
            % (title, ident("DELTA", number), ident("SPEC", number))
            + "### Requirement: %s rule [%s]\n**Creates:** %s\n\n%s\n\n%s#### Scenario: Case [%s]\n%s"
            % (title, ident("DELTA", number + 1), ident("REQ", number), text, extra, ident("SCN", number), STEPS))


def new_spec_file(number, title="Fees", text="The system SHALL charge a fee."):
    return ("# %s [%s]\n\n## Purpose\nWhat it is about.\n\n## Requirements\n\n### Requirement: %s rule [%s]\n%s\n\n"
            "#### Scenario: Case [%s]\n%s" % (title, ident("SPEC", number), title, ident("REQ", number), text,
                                               ident("SCN", number), STEPS))


def without_ids(text):
    return re.sub(r" \[(?:SPEC|REQ|SCN|DELTA)-[0-9A-Z]{12}\]", "", text)


def idea(depends=()):
    text = "# Change\n\n## What and why\nx\n\n"
    if depends:
        text += "## Depends on\n\n" + "".join("- %s: needs it\n" % d for d in depends) + "\n"
    return text + "## Open Questions\n\nNone\n"


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.addCleanup(self.tmp.cleanup)

    def write(self, path, text):
        full = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "wb") as f:
            f.write(text if isinstance(text, bytes) else text.encode("utf-8"))

    def read(self, path):
        with open(os.path.join(self.root, path), "rb") as f:
            return f.read().decode("utf-8")

    def exists(self, path):
        return os.path.exists(os.path.join(self.root, path))

    def living(self, text=LIVING, other=OTHER_SPEC):
        self.write("specs/" + CAP, text)
        if other:
            self.write("specs/" + OTHER, other)

    def change(self, name, delta=None, depends=(), cap=CAP):
        self.write("changes/%s/idea.md" % name, idea(depends))
        if delta is not None:
            self.write("changes/%s/specs/%s" % (name, cap), delta)

    def run_tool(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = hive.main(["--root", self.root] + list(argv))
        return code, out.getvalue()

    def tree(self):
        digest = {}
        for folder, _, files in os.walk(self.root):
            for name in files:
                path = os.path.join(folder, name)
                with open(path, "rb") as f:
                    digest[os.path.relpath(path, self.root).replace(os.sep, "/")] = hashlib.sha256(f.read()).hexdigest()
        return digest

    def refuses(self, *argv, says=(), code=1):
        """The command ends with this status, names all of this, and changes no file."""
        before = self.tree()
        status, out = self.run_tool(*argv)
        self.assertEqual(status, code, out)
        for text in [says] if isinstance(says, str) else says:
            self.assertIn(text, out)
        self.assertEqual(self.tree(), before, "a file was changed")
        return out

    def fits(self, *argv):
        before = self.tree()
        status, out = self.run_tool(*(argv or ("validate", "c")))
        self.assertEqual(status, 0, out)
        self.assertEqual(self.tree(), before, "a file was changed")
        return out

    def projection(self, change="c", cap=CAP):
        status, out = self.run_tool("project", change, cap)
        self.assertEqual(status, 0, out)
        head, text = out.split("\n", 1)
        self.assertIn("(with the change carried out)", head)
        return text

    def gives(self, delta, expected, living=LIVING):
        """The delta fits, and carrying it out gives exactly this file."""
        self.living(living)
        self.change("c", delta)
        self.fits()
        self.assertEqual(self.projection(), expected)


class FormatDocument(Case):
    """The examples of plugin/docs/specification-format.md are what the script accepts and what it makes of them."""

    def test_the_example_is_completed_validated_and_consolidated(self):
        living, draft = example("living"), example("delta")
        self.write("specs/" + CAP, living)
        self.write("changes/c/idea.md", idea())
        self.write("changes/c/specs/" + CAP, draft)
        self.assertEqual(self.run_tool("validate", "c")[0], 1)
        for command in (("assign", "c"), ("validate", "c"), ("consolidate", "c"), ("validate",)):
            if command == ("validate",):
                out = self.run_tool("validate")[1]
                added = re.search(r"Club restoration \[(REQ-\w{12})\]", self.read("specs/" + CAP)).group(1)
                self.assertEqual(out.count("'%s'" % added), 1, "a consolidated change that is still there is told once per ID: " + out)
                shutil.rmtree(os.path.join(self.root, "changes", "c"))
            status, out = self.run_tool(*command)
            self.assertEqual(status, 0, (command, out))
            if command[0] == "assign":
                completed = self.read("changes/c/specs/" + CAP)
        self.assertEqual(len(re.findall(r"^#+ .* \[DELTA-", completed, re.M)), 5, completed)
        self.assertIn("**Before:** The system SHALL allow an owner of a club to delete it at any time.\n", completed)
        added = draft.split("## ADDED Requirements\n")[1].split("## MODIFIED Requirements")[0].rstrip("\n") + "\n"
        after = [part.split("\n\n#")[0].strip("\n") for part in draft.split("**After:**")[1:]]
        refused = draft.split("#### ADDED Scenario: ")[1]
        expected = without_ids(living)
        for old, new in (("The system SHALL allow an owner of a club to delete it at any time.", after[0]),
                         ("A club belongs to the people who run it.", after[1].strip()),
                         ("- **WHEN** an owner of the club deletes it\n- **THEN** the club and its data are removed", after[2])):
            self.assertEqual(expected.count(old), 1, old)
            expected = expected.replace(old, new)
        self.assertEqual(without_ids(self.read("specs/" + CAP)), expected + "\n#### Scenario: " + refused + added)
        for element in re.findall(r"\[(?:SPEC|REQ|SCN)-\w{12}\]", living):
            self.assertIn(element, self.read("specs/" + CAP))

    def test_the_completed_operation_shown_has_the_form_the_script_writes(self):
        """The document's own completed operation, with its prerequisite left out, carried out on its living example."""
        with open(FORMAT, encoding="utf-8") as f:
            shown = re.search(r"```markdown\n(### Requirement: Club deletion \[DELTA-.*?)```", f.read(), re.S).group(1)
        self.assertIn("**Depends on:** DELTA-", shown)
        title = example("living").split("\n")[0]
        self.write("specs/" + CAP, example("living"))
        self.write("changes/c/idea.md", idea())
        self.write("changes/c/specs/" + CAP, title + "\n\n## MODIFIED Requirements\n\n"
                   + re.sub(r"\*\*Depends on:\*\*.*\n", "", shown))
        before = self.read("changes/c/specs/" + CAP)
        for command in ("validate", "assign"):
            status, out = self.run_tool(command, "c")
            self.assertEqual(status, 0, out)
        self.assertEqual(self.read("changes/c/specs/" + CAP), before)


class WritingFiles(Case):
    """What writing several files guarantees: `Writing fails midway` of Consolidation, `All or nothing` of Assigning."""

    def three(self):
        self.living()
        self.write("changes/c/idea.md", idea())
        for n, name in enumerate(("a", "b", "c")):
            self.write("changes/c/specs/new/%s.md" % name, new_spec(200 + 10 * n, "New " + name))

    def fail_at(self, call, act, function="replace"):
        real, calls = getattr(os, function), []

        def failing(*args):
            calls.append(args)
            if len(calls) == call:
                act()
            return real(*args)

        setattr(os, function, failing)
        self.addCleanup(setattr, os, function, real)
        return calls

    def assertPutBack(self, act, says, *command):
        before = self.tree()
        calls = self.fail_at(2, act)
        code, out = self.run_tool(*(command or ("consolidate", "c")))
        self.assertGreaterEqual(len(calls), 2)
        self.assertNotEqual(code, 0)
        self.assertIn(says, out)
        self.assertIn("put back", out)
        self.assertEqual(self.tree(), before)       # a .hive-*.tmp would be in the tree
        self.assertFalse(self.exists("specs/new"))

    def test_ordinary_error(self):
        self.three()

        def act():
            raise OSError("disk full")
        self.assertPutBack(act, "disk full")

    def test_ctrl_c(self):
        self.three()

        def act():
            raise KeyboardInterrupt
        self.assertPutBack(act, "interrupted")

    @unittest.skipUnless(hasattr(signal, "SIGTERM") and os.name == "posix", "no such signal on this platform")
    def test_termination_signal(self):
        self.three()
        handler = signal.getsignal(signal.SIGTERM)
        self.assertPutBack(lambda: os.kill(os.getpid(), signal.SIGTERM), "SIGTERM")
        self.assertEqual(signal.getsignal(signal.SIGTERM), handler)

    @unittest.skipUnless(os.name == "posix", "no such signal on this platform")
    def test_ctrl_c_as_the_signal(self):
        self.three()
        self.assertPutBack(lambda: os.kill(os.getpid(), signal.SIGINT), "SIGINT")

    def test_every_new_text_is_written_before_the_first_file_is_put_in_place(self):
        self.three()
        seen = []
        self.fail_at(1, lambda: seen.extend(n for n in os.listdir(os.path.join(self.root, "specs", "new"))))
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
        self.assertEqual(len([n for n in seen if n.startswith(".hive-") and n.endswith(".tmp")]), 3)
        self.assertEqual(sorted(os.listdir(os.path.join(self.root, "specs", "new"))), ["a.md", "b.md", "c.md"])

    def test_deletion_that_fails_puts_back_the_file_written_before(self):
        self.living()
        self.change("c", HEAD + op("## MODIFIED Purpose", 1, SPEC1, before="How a club is archived and deleted, and who may do it.",
                                   after="New."))
        self.write("changes/c/specs/" + OTHER, REMOVE_OTHER)
        before = self.tree()
        written = []

        def act():
            written.append(self.read("specs/" + CAP) != LIVING)
            raise OSError("not permitted")
        self.fail_at(1, act, "remove")
        code, out = self.run_tool("consolidate", "c")
        self.assertEqual((code, written), (1, [True]), out)
        self.assertEqual(self.tree(), before)

    def test_existing_file_keeps_its_permissions(self):
        self.living()
        path = os.path.join(self.root, "specs", CAP)
        os.chmod(path, 0o640)
        self.change("c", HEAD + modified(restate()))
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
        self.assertEqual(os.stat(path).st_mode & 0o777, 0o640)


REMOVE_OTHER = "# Other [SPEC-000000000009]\n\n" + op("## REMOVED Specification", 90, ident("SPEC", 9), before="Something else.",
                                                     reason="gone") \
    + "## REMOVED Requirements\n\n" + op("### Requirement: Rule", 91, ident("REQ", 9), reason="gone", before="""The system SHALL do x.

#### Scenario: Case [SCN-000000000009]
- **WHEN** x
- **THEN** y""")


class Identities(Case):
    """Heading that holds an ID or the remains of one; Living specifications without IDs; Random and unique."""

    def heading(self, text, kind="REQ"):
        h = hive.Heading(text, (kind,))
        return "identified" if h.id else "damaged" if h.damage else "without", h.name

    def test_endings_of_a_heading(self):
        for ending in ("[REQ-4F8N2R6D7W3K]",):
            self.assertEqual(self.heading("Order cancellation " + ending), ("identified", "Order cancellation"))
        for ending in ("[REQ-4F8N2R6D7W3]", "[req-4f8n2r6d7w3k]", "[REQ-4F8N2R6D7W3O]", "REQ-4F8N2R6D7W3K",
                       "[REQ-4F8N2R6D7W3K", "[SCN-4F8N2R6D7W3K]",
                       "[4F8N2R6D7W3K]", "[RQE-4F8N2R6D7W3K]", "[REQ 4F8N2R6D7W3K]", "[PAYMENTSTATE]"):
            with self.subTest(ending):
                self.assertEqual(self.heading("Order cancellation " + ending), ("damaged", "Order cancellation"))
        # Names, and what is not recognized as the remains of an ID.
        for ending in ("[EU]", "[2024]", "[HTTP-503]", "[B2B]", "PAYMENTSTATE", "202612221430",
                       "[RQE-4F8N2R]", "4F8N2R6D7W3K", "[4f8n2r6d7w3k]", "[REQ-4F8N2R6D7W3K] again"):
            with self.subTest(ending):
                self.assertEqual(self.heading("Order cancellation " + ending), ("without", "Order cancellation " + ending))

    def test_right_kind_by_place(self):
        for kind in ("SPEC", "REQ", "SCN", "DELTA"):
            for other in ("SPEC", "REQ", "SCN", "DELTA"):
                self.assertEqual(self.heading("x [%s]" % ident(other, 5), kind)[0],
                                 "identified" if kind == other else "damaged")

    MIXED = """An introduction   with spaces

# Club lifecycle  \t

## Purpose
x

## Requirements

Some   oddly  spaced intro.

### Requirement: One [REQ-000000000001]
The system SHALL x.

```
### Requirement: Not one
```

#### Scenario: Damaged [SCN-00000000001]
- **WHEN** x

#### Scenario: Plain [EU]
- **WHEN** x

### Requirement: Two
The system SHALL y.

#### Scenario: Plain
- **WHEN** x

## Notes

* kept   exactly

"""

    def test_adds_what_is_missing_and_nothing_else(self):
        for eol in ("\n", "\r\n"):
            text = self.MIXED.replace("\n", eol)
            self.write("specs/" + CAP, text)
            self.write("specs/" + OTHER, OTHER_SPEC)
            code, out = self.run_tool("assign", "--living")
            self.assertEqual(code, 1, out)          # the damaged heading is a fault that was reported
            after = self.read("specs/" + CAP)
            added = re.findall(r"\[((?:SPEC|REQ|SCN)-[0-9A-Z]{12})\]", after)
            added.remove(REQ1)
            self.assertEqual(len(added), 4)
            stripped = after
            for i in added:
                stripped = stripped.replace(" [%s]" % i, "")
            self.assertEqual(stripped, text)
            self.assertIn("#### Scenario: Damaged [SCN-00000000001]" + eol, after)
            self.assertIn("Damaged [SCN-00000000001]", out)
            for name, i in zip(("specification 'Club lifecycle'", "scenario 'Plain [EU]'", "requirement 'Two'", "scenario 'Plain'"), added):
                self.assertIn("  %s %s\n" % (name, i), out)
            report = out.split("ID(s) added")[0]
            self.assertEqual(report.count("specs/"), 1)
            self.assertEqual(len(re.findall(r"-[0-9A-Z]{12}\n", report)), 4)
            self.assertEqual(self.read("specs/" + OTHER), OTHER_SPEC)
            before = self.tree()
            self.run_tool("assign", "--living")
            self.assertEqual(self.tree(), before)

    def test_id_that_is_used_somewhere_is_not_assigned(self):
        self.living(LIVING.replace(" [REQ-000000000002]", ""))
        self.write("ideas/x/idea.md", "It named REQ-111111111111 once.\n")
        self.write("changes/.x.hive-migrate/specs/a.md", "### Requirement: A [REQ-222222222222]\n")
        bodies = ["1" * 12, "2" * 12, "3" * 12]
        real = hive.random_body
        self.addCleanup(setattr, hive, "random_body", real)
        hive.random_body = lambda: bodies.pop(0)
        self.assertEqual(self.run_tool("assign", "--living")[0], 0)
        self.assertIn("### Requirement: Club deletion [REQ-333333333333]\n", self.read("specs/" + CAP))

    def test_ids_are_random_and_well_formed(self):
        self.assertIs(hive.secrets.choice.__self__.__class__, hive.secrets.SystemRandom)
        bodies = {hive.random_body() for _ in range(200)}
        self.assertEqual(len(bodies), 200)
        self.assertEqual(set("".join(bodies)) - set("0123456789ABCDEFGHJKMNPQRSTVWXYZ"), set())
        self.assertTrue(all(len(b) == 12 for b in bodies))

    def test_second_file_that_cannot_be_written_puts_the_first_back(self):
        self.living(without_ids(LIVING), without_ids(OTHER_SPEC))
        before, real, calls = self.tree(), os.replace, []
        self.addCleanup(setattr, os, "replace", real)

        def failing(a, b):
            calls.append(b)
            if len(calls) == 2:
                raise OSError("disk full")
            return real(a, b)
        os.replace = failing
        self.assertEqual(self.run_tool("assign", "--living")[0], 1)
        self.assertEqual(self.tree(), before)

    def test_specification_without_a_title_is_reported(self):
        self.living(other="## Purpose\nx\n")
        out = self.refuses("assign", "--living", says="has no title")
        self.assertIn("0 ID(s) added", out)


class StartingPoints(Case):
    """What a starting point is compared by; the report of a difference."""

    def both_ways(self, text):
        lines = hive.write_before(text)
        label = hive.RE_LABEL.match(lines[0].rstrip("\n"))
        return label.group(2) if label.group(2) else hive.read_quote(lines[1:])[0], lines

    def test_comes_back_character_for_character(self):
        text = "- **WHEN** x\n    indented\n\ttab\nspaces at the end   \n   \n\n> quoted\n\u00a0\n# heading"
        self.assertEqual(self.both_ways(text)[0], text)
        self.assertEqual(self.both_ways("One line")[1], ["**Before:** One line\n"])

    def test_text_that_begins_or_ends_with_a_space_is_not_put_on_the_line_of_its_label(self):
        for text in (" One line", "One line ", "\tOne line"):
            back, lines = self.both_ways(text)
            self.assertEqual((back, len(lines)), (text, 2))

    def test_what_makes_no_difference(self):
        for a, b in (("a\nb", "a\r\nb\r\n"), ("a", "\n \t\na\n   \n\n")):
            self.assertEqual(hive.content(a), hive.content(b))

    def assertDiffers(self, a, b, *said):
        self.assertNotEqual(hive.content(a), hive.content(b))
        report = hive.difference(a, b)
        for side in (a, b):
            for line in hive.content(side):
                self.assertIn("  | " + line, report)
        for text in said:
            self.assertTrue(any(text in line for line in report), "%r not in %r" % (text, report))

    def test_space_at_the_end_of_a_line(self):
        self.assertDiffers("one\ntwo \nthree", "one\ntwo\nthree",
                           "line 2, column 4: Before has a space, the specification has the end of the line")

    def test_blank_line_inside(self):
        self.assertDiffers("one\n\ntwo", "one\ntwo", "only Before has a blank line after line 1 ('one')")

    def test_tab_in_a_blank_line_inside(self):
        self.assertDiffers("one\n\ntwo", "one\n\t\ntwo", "line 2, column 1: Before has the end of the line, the specification has a tab")

    def test_line_broken_elsewhere(self):
        self.assertDiffers("one two\nthree", "one\ntwo three")

    def test_character_that_looks_like_another(self):
        self.assertDiffers("one two", "one\u00a0two", "column 4: Before has a space, the specification has NO-BREAK SPACE (U+00A0)")
        self.assertDiffers("a\u200bb", "ab", "ZERO WIDTH SPACE (U+200B)")

    def test_difference_that_can_be_seen_gets_no_further_line(self):
        self.assertEqual(len(hive.difference("one", "two")), 4)


class Operations(Case):
    """Consolidation and Text that no operation targets: one test for each row of the table of operations."""

    def test_new_specification(self):
        self.living()
        self.change("c", new_spec(200), cap="billing/fees.md")
        self.fits()
        self.assertEqual(self.projection("c", "billing/fees.md"), new_spec_file(200))

    def test_title(self):
        self.gives(HEAD + op("## RENAMED Specification", 1, SPEC1, before="Club lifecycle", after="Clubs"),
                   LIVING.replace("# Club lifecycle [", "# Clubs [", 1))

    def test_purpose(self):
        self.gives(HEAD + op("## MODIFIED Purpose", 1, SPEC1, before="How a club is archived and deleted, and who may do it.",
                             after="New purpose."),
                   LIVING.replace("How a club is archived and deleted, and who may do it.", "New purpose."))

    def test_specification_removed(self):
        self.living()
        self.change("c", REMOVE_OTHER, cap=OTHER)
        self.fits()
        self.assertEqual(self.projection("c", OTHER), "(the specification is removed)\n")
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
        self.assertFalse(self.exists("specs/" + OTHER))
        self.assertEqual(self.read("specs/" + CAP), LIVING)

    def test_requirement_added(self):
        self.gives(RESTORATION, RESTORED)

    def test_requirement_added_with_rationale_and_references(self):
        text = "The system SHALL do z.\n\n**References:**\n- [REQ-000000000009]\n\n**Rationale:** Because.\n\n#### Scenario: Z [SCN-000000000102]\n" + STEPS
        self.gives(HEAD + "## ADDED Requirements\n\n" + op("### Requirement: Z", 102, creates=ident("REQ", 102), body=text),
                   LIVING + "\n### Requirement: Z [REQ-000000000102]\n" + text)

    def test_statement_changed_leaves_the_rationale(self):
        self.gives(HEAD + modified(restate()), LIVING.replace(STATEMENT, "The system SHALL allow an owner to delete an archived club.\n"))

    def test_requirement_renamed(self):
        self.gives(HEAD + "## RENAMED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before="Club deletion", after="Club removal"),
                   LIVING.replace("### Requirement: Club deletion", "### Requirement: Club removal"))

    def test_requirement_removed(self):
        body = LIVING.split("### Requirement: Club deletion [REQ-000000000002]\n")[1]
        self.assertIn("#### Scenario:", body)
        self.gives(HEAD + "## REMOVED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before=body, reason="gone"),
                   LIVING.split("\n### Requirement: Club deletion")[0])

    def test_rationale_added(self):
        self.gives(HEAD + modified("### Requirement: Club archiving [REQ-000000000001]\n\n",
                                   op("#### ADDED Rationale", 1, REQ1, after="Seasons end.")),
                   LIVING.replace("archive it.\n", "archive it.\n\n**Rationale:** Seasons end.\n"))

    def test_rationale_modified_leaves_the_statement(self):
        statement = "The system SHALL allow  an owner\nof a club to delete it   \nat any time.\n\n\n"
        living = LIVING.replace(STATEMENT + "\n", statement)
        self.gives(HEAD + modified(DELETION, op("#### MODIFIED Rationale", 1, REQ2, before="A club belongs to the people who run it.",
                                                after="First line,\nand a second.")),
                   living.replace("A club belongs to the people who run it.", "First line,\nand a second."), living)

    def test_rationale_removed(self):
        self.gives(HEAD + modified(DELETION, op("#### REMOVED Rationale", 1, REQ2, before="A club belongs to the people who run it.", reason="no longer")),
                   LIVING.replace("**Rationale:** A club belongs to the people who run it.\n\n", ""))

    def test_scenario_added(self):
        self.gives(HEAD + modified(DELETION, op("#### ADDED Scenario: Member tries", 1, creates=ident("SCN", 103), body=STEPS)),
                   LIVING + "\n#### Scenario: Member tries [SCN-000000000103]\n" + STEPS)

    def test_scenario_modified(self):
        self.gives(HEAD + modified(DELETION, op("#### MODIFIED Scenario: Owner deletes a club", 1, SCN2, after=STEPS,
                                                before="- **WHEN** an owner of the club deletes it\n- **THEN** the club and its data are removed")),
                   LIVING.split("- **WHEN** an owner of the club deletes it")[0] + STEPS)

    def test_scenario_renamed(self):
        self.gives(HEAD + modified(DELETION, op("#### RENAMED Scenario: Owner deletes a club", 1, SCN2, before="Owner deletes a club", after="Gone")),
                   LIVING.replace("Scenario: Owner deletes a club", "Scenario: Gone"))

    def test_scenario_removed(self):
        self.gives(HEAD + modified(DELETION, op("#### REMOVED Scenario: Second", 1, ident("SCN", 3), before=STEPS, reason="no longer wanted")),
                   LIVING, LIVING + "\n#### Scenario: Second [SCN-000000000003]\n" + STEPS)

    def test_operation_nested_below_a_requirement_that_changes_itself(self):
        self.gives(HEAD + modified(restate(), op("#### RENAMED Scenario: Owner deletes a club", 2, SCN2, before="Owner deletes a club", after="Gone")),
                   LIVING.replace(STATEMENT, "The system SHALL allow an owner to delete an archived club.\n")
                   .replace("Scenario: Owner deletes a club", "Scenario: Gone"))

    def test_requirement_that_is_renamed_and_changed(self):
        self.gives(HEAD + "## RENAMED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before="Club deletion", after="Club removal")
                   + modified(restate(2), op("#### MODIFIED Scenario: Owner deletes a club", 3, SCN2, after=STEPS,
                                             before="- **WHEN** an owner of the club deletes it\n- **THEN** the club and its data are removed")),
                   LIVING.split("### Requirement: Club deletion")[0] + "### Requirement: Club removal [REQ-000000000002]\n"
                   "The system SHALL allow an owner to delete an archived club.\n\n**Rationale:** A club belongs to the people who run it.\n\n"
                   "#### Scenario: Owner deletes a club [SCN-000000000002]\n" + STEPS)

    def test_before_that_holds_headings_and_a_code_block_starts_no_operation(self):
        content = "The system SHALL x.\n\n```\n## REMOVED Requirements\n### Requirement: Fake\n```\n\n#### Scenario: S [SCN-000000000004]\n" + STEPS
        living = LIVING + "\n### Requirement: Third [REQ-000000000003]\n" + content
        self.gives(HEAD + "## REMOVED Requirements\n\n" + op("### Requirement: Third", 1, ident("REQ", 3), before=content, reason="gone")
                   + modified(restate(2)), LIVING.replace(STATEMENT, "The system SHALL allow an owner to delete an archived club.\n"), living)

    def test_text_no_operation_targets_stays_as_it_is(self):
        living = LIVING.replace("## Requirements\n", "## Requirements\n\nSome   oddly  spaced intro.\n") + "\n## Notes\n\n* kept   exactly\n"
        self.gives(HEAD + modified(restate()), living.replace(STATEMENT, "The system SHALL allow an owner to delete an archived club.\n"), living)

    def test_added_items_follow_the_last_one_in_the_order_listed(self):
        def added(name, n):
            return op("### Requirement: " + name, n, creates=ident("REQ", n),
                      body="The system SHALL x.\n\n#### Scenario: s [%s]\n%s" % (ident("SCN", n), STEPS))
        delta = HEAD + "## ADDED Requirements\n\n" + added("Zeta", 110) + added("Alpha", 111) + modified(
            "### Requirement: Club archiving [REQ-000000000001]\n\n",
            op("#### ADDED Scenario: Second", 1, creates=ident("SCN", 120), body=STEPS), op("#### ADDED Scenario: First", 2, creates=ident("SCN", 121), body=STEPS))
        self.living()
        self.change("c", delta)
        result = hive.parse_living(self.projection())
        self.assertEqual([r.name for r in result.reqs], ["Club archiving", "Club deletion", "Zeta", "Alpha"])
        self.assertEqual([s.name for s in result.requirement("Club archiving").scenarios], ["Owner archives an active club", "Second", "First"])

    def test_rewritten_block_has_one_blank_line_after_it(self):
        self.gives(HEAD + modified("### Requirement: Club deletion [DELTA-000000000001]\n**Target:** REQ-000000000002\n\n\n**Before:**\n> " + STATEMENT
                                   + "\n\n**After:**\n\n\nThe system SHALL delete.\n\n\n\n"), LIVING.replace(STATEMENT, "The system SHALL delete.\n"))

    def test_heading_inside_a_code_block_is_text(self):
        for fence, inside in (("```", "### Requirement: Not one\n## Not a section\n"), ("~~~~", "~~~\n```\n### Requirement: Not one\n")):
            living = LIVING + "\n%s\n%s%s\n" % (fence, inside, fence)
            spec = hive.parse_living(living)
            self.assertEqual([r.name for r in spec.reqs], ["Club archiving", "Club deletion"])
            self.assertEqual(spec.render(), living)

    def test_windows_line_endings_are_kept(self):
        living = LIVING.replace("\n", "\r\n")
        self.gives(HEAD + modified(restate()), living.replace(STATEMENT.strip(), "The system SHALL allow an owner to delete an archived club."), living)

    def test_specification_that_was_moved(self):
        self.living()
        self.change("c", HEAD + modified(restate()))
        os.rename(os.path.join(self.root, "specs", CAP), os.path.join(self.root, "specs", "moved.md"))
        out = self.fits()
        self.assertIn("note: the specification stands at specs/moved.md now", out)
        self.assertIn("specs/moved.md", self.run_tool("project", "c")[1].split("\n")[0])
        code, out = self.run_tool("consolidate", "c")
        self.assertEqual(code, 0)
        self.assertIn("specs/moved.md", out)
        self.assertIn("delete an archived club", self.read("specs/moved.md"))
        self.assertFalse(self.exists("specs/" + CAP))

    def test_nothing_of_the_delta_stays_in_specs(self):
        self.living()
        self.change("c", RESTORATION + "\n" + modified(restate(), op("#### REMOVED Rationale", 2, REQ2, reason="gone",
                                                                     before="A club belongs to the people who run it.")))
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
        text = self.read("specs/" + CAP)
        self.assertIn("[REQ-000000000101]", text)
        self.assertIn("[SCN-000000000101]", text)
        for word in ("DELTA-", "Before", "Reason", "Creates", "Target", "ADDED", "MODIFIED"):
            self.assertNotIn(word, text)


class RunningACommand(Case):
    """Requirement: Running a command."""

    def test_change_that_does_not_exist(self):
        for command in ("validate", "project", "consolidate", "status", "related", "assign", "withdraw"):
            self.assertIn("there is no change 'nope'", self.refuses(command, "nope", code=2))

    def test_change_without_deltas(self):
        self.living(without_ids(LIVING))        # treated as before, also while specifications lack IDs
        self.change("refactor")
        for command in ("validate", "consolidate", "assign"):
            self.assertIn("no delta specifications", self.fits(command, "refactor"))

    def test_as_a_skill_runs_it(self):
        """From the root of the project, with the path of an installed copy, as the skills say."""
        installed = os.path.join(self.root, "installed", "hive", "scripts")
        os.makedirs(installed)
        shutil.copy(SCRIPT, installed)
        self.root = os.path.join(self.root, "project")
        self.living()
        self.change("c", RESTORATION)

        def run(*argv):
            return subprocess.run([sys.executable, os.path.join(installed, "hive.py")] + list(argv),
                                  cwd=self.root, capture_output=True, text=True)

        self.assertEqual(run("validate", "c").returncode, 0)
        self.assertEqual(run("validate", "c", "--living").returncode, 0)
        self.assertEqual(run("project", "c").stdout, "===== specs/%s (with the change carried out) =====\n%s" % (CAP, RESTORED))
        self.assertIn("would be changed", run("consolidate", "c", "--dry-run").stdout)
        self.assertEqual(run("consolidate", "c").returncode, 0)
        self.assertEqual(self.read("specs/" + CAP), RESTORED)
        self.assertIn("does not fit", run("status").stdout)   # the delta is carried out; the folder is still there
        self.assertEqual(run("validate", "nope").returncode, 2)


class NotInThePresentFormat(Case):
    """Earlier format; Draft that is not completed; Living specification without IDs."""

    COMMANDS = ("validate", "project", "consolidate")
    EARLIER = {
        "'**To**:'": "## RENAMED Requirements\n\n### Requirement: Club deletion\n**To**: Club removal\n",
        "'**Reason**:'": "## REMOVED Requirements\n\n### Requirement: Club deletion\n**Reason**: gone\n",
        "'## REMOVED Capability'": "## REMOVED Capability\n**Reason**: gone\n",
        "text without '**After:**'": "## MODIFIED Requirements\n\n### Requirement: Club deletion\n\n#### MODIFIED Scenario: Owner deletes a club\n" + STEPS,
    }

    def test_draft_is_not_completed_on_the_way(self):
        self.living()
        self.change("c", DRAFT)
        for command in self.COMMANDS:
            self.refuses(command, "c", says=("not completed", "assign c", "MODIFIED requirement 'Club deletion': its ID, Target, Before",
                                             "ADDED requirement 'Club restoration': its ID, Creates, the ID of scenario 'Owner restores an archived club'"))

    def test_each_mark_of_the_earlier_format(self):
        self.living()
        for mark, delta in self.EARLIER.items():
            self.change("c", delta)
            line = next(n for n, l in enumerate(delta.split("\n"), 1) if l.startswith(
                {"'**To**:'": "**To**", "'**Reason**:'": "**Reason**", "'## REMOVED Capability'": "## REMOVED C"}.get(mark, "- **WHEN**")))
            for command in self.COMMANDS:
                with self.subTest(mark=mark, command=command):
                    self.refuses(command, "c", says=("earlier format", mark, "in line %d" % line))

    def test_earlier_statement_and_purpose(self):
        self.living()
        for delta in ("## MODIFIED Requirements\n\n### Requirement: Club deletion\nThe system SHALL x.\n", "## MODIFIED Purpose\nNew.\n"):
            self.change("c", delta)
            self.refuses("validate", "c", says=("earlier format", "text without '**After:**'"))

    def test_operation_with_its_id_and_a_wrong_label_is_malformed(self):
        self.living()
        self.change("c", HEAD + "## REMOVED Requirements\n\n### Requirement: Club deletion [DELTA-000000000001]\n**Target:** REQ-000000000002\n\n"
                    "**Before:**\n> x\n\n**Reason**: gone\n")
        for command in self.COMMANDS:
            self.assertNotIn("earlier format", self.refuses(command, "c", says="has no '**Reason:**'"))

    def test_living_specification_without_ids_holds_up_every_change_with_deltas(self):
        lacking = OTHER_SPEC.replace(" [SCN-000000000009]", "")
        self.living(other=lacking)
        self.change("c", RESTORATION)
        self.change("d", DRAFT)
        for command in self.COMMANDS:
            out = self.refuses(command, "c", says=("specs/other.md: 1 without an ID", "assign --living"))
            self.assertNotIn(CAP, out)
        for command in (("assign", "d"), ("assign", "c", "--renew", ident("DELTA", 101))):
            self.refuses(*command, says="specs/other.md: 1 without an ID")

    def test_damaged_id_does_not_hold_up_a_change_that_does_not_use_it(self):
        self.living(other=OTHER_SPEC.replace("[SCN-000000000009]", "[SCN-00000000009]"))
        self.change("c", RESTORATION)
        for command in self.COMMANDS:
            self.assertEqual(self.run_tool(command, "c")[0], 0)


class Validation(Case):
    """Requirement: Validation of a delta. Each delta breaks only the rule of its test."""

    def rejects(self, delta, *says, living=LIVING, other=OTHER_SPEC, count=1, cap=CAP):
        self.living(living, other)
        self.change("c", delta, cap=cap)
        out = self.refuses("validate", "c", says=says)
        self.assertEqual(len(re.findall(r"^  - ", out, re.M)), count, out)
        before = self.tree()
        self.assertEqual(self.run_tool("consolidate", "c")[0], 1)
        self.assertEqual(self.tree(), before)
        return out

    def test_delta_that_fits(self):
        self.living()
        self.change("c", RESTORATION)
        self.assertEqual(self.fits(), "specs/%s: fits the projected state\n" % CAP)

    def test_named_item_that_does_not_exist(self):
        self.rejects(HEAD + modified(op("### Requirement: Nope", 1, ident("REQ", 77), before="x", after="It SHALL x.")),
                     "requirement 'Nope' [DELTA-000000000001]", "'REQ-000000000077' leads to nothing")
        self.rejects(HEAD + modified(DELETION, op("#### MODIFIED Scenario: Nope", 1, ident("SCN", 77), before="x", after=STEPS)),
                     "scenario 'Nope'", "SCN-000000000077")
        self.rejects("# Gone [SPEC-000000000077]\n\n" + modified(restate()), "SPEC-000000000077")

    def test_target_in_another_specification(self):
        self.rejects(HEAD + modified(op("### Requirement: Rule", 1, ident("REQ", 9), before="The system SHALL do x.", after="It SHALL y.")),
                     "the specification of the delta does not hold requirement 'Rule' [REQ-000000000009]")

    def test_target_below_another_requirement(self):
        self.rejects(HEAD + modified("### Requirement: Club archiving [REQ-000000000001]\n\n",
                                     op("#### RENAMED Scenario: Owner deletes a club", 1, SCN2, before="Owner deletes a club", after="Gone")),
                     "stands below requirement 'Club archiving'")

    BODY2 = LIVING.split("### Requirement: Club deletion [REQ-000000000002]\n")[1]

    def test_contradicting_operations(self):
        removal = "## REMOVED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before=self.BODY2, reason="x")
        said = "requirement 'Club deletion' [REQ-000000000002] is removed and also modified, renamed or added to"
        self.rejects(HEAD + modified(restate(2)) + removal, said)
        self.rejects(HEAD + "## RENAMED Requirements\n\n" + op("### Requirement: Club deletion", 2, REQ2, before="Club deletion", after="x") + removal, said)
        self.rejects(HEAD + modified(DELETION, op("#### ADDED Scenario: S", 2, creates=ident("SCN", 5), body=STEPS)) + removal, said)

    def test_two_items_with_the_same_name(self):
        self.rejects(HEAD + "## RENAMED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before="Club deletion", after="Club archiving"),
                     "requirement 'Club archiving' would exist more than once")
        self.rejects(RESTORATION.replace("Requirement: Club restoration", "Requirement: Club archiving"),
                     "requirement 'Club archiving' would exist more than once")
        self.rejects(HEAD + modified(DELETION, op("#### ADDED Scenario: Owner deletes a club", 1, creates=ident("SCN", 5), body=STEPS)),
                     "scenario 'Owner deletes a club' would exist more than once")

    def test_identity_that_is_not_unique(self):
        twice = OTHER_SPEC.replace("[SCN-000000000009]", "[SCN-000000000002]")
        delta = HEAD + modified(DELETION, op("#### RENAMED Scenario: Owner deletes a club", 1, SCN2, before="Owner deletes a club", after="Gone"))
        self.rejects(delta, "more than one element", "scenario 'Owner deletes a club' [SCN-000000000002] in specs/clubs/lifecycle.md",
                     "scenario 'Case' [SCN-000000000002] in specs/other.md", other=twice)
        self.rejects(RESTORATION.replace("SCN-000000000101", "SCN-000000000009"), "already established", "'Case' [SCN-000000000009] in specs/other.md")
        self.rejects(HEAD + modified(restate(1), op("#### RENAMED Scenario: Owner deletes a club", 1, SCN2, before="Owner deletes a club", after="Gone")),
                     "'DELTA-000000000001' is the ID of more than one operation", count=2)

    def test_plain_purpose_for_an_existing_specification(self):
        self.rejects(HEAD + "## Purpose\nNew.\n\n" + modified(restate()), "plain '## Purpose' is not allowed")

    def test_last_requirement_removed(self):
        self.rejects("# Other [SPEC-000000000009]\n\n" + REMOVE_OTHER[REMOVE_OTHER.index("## REMOVED Requirements"):], "removes the last requirement", cap=OTHER)

    def test_incomplete_removal_of_a_specification(self):
        head = "# Other [SPEC-000000000009]\n\n"
        only = head + op("## REMOVED Specification", 90, ident("SPEC", 9), before="Something else.", reason="gone")
        self.rejects(only, "does not list requirement 'Rule' [REQ-000000000009]", cap=OTHER)
        self.rejects(REMOVE_OTHER + "## RENAMED Specification [DELTA-000000000095]\n**Target:** SPEC-000000000009\n\n**Before:** Other\n\n**After:** X\n",
                     "holds no other operations", cap=OTHER)
        self.rejects(REMOVE_OTHER, "content the delta does not account for: '## Notes'", other=OTHER_SPEC + "\n## Notes\nx\n", cap=OTHER)

    def test_malformed_operation(self):
        for delta, said in (
                (HEAD + "## REMOVED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before=self.BODY2), "has no '**Reason:**'"),
                (HEAD + modified(op("### Requirement: Club deletion", 1, REQ2, before=STATEMENT)), "has no '**After:**'"),
                (HEAD + modified(restate(after="It is deleted.")), "no SHALL or MUST"),
                (HEAD + modified(restate(after="It SHALL x.\n\n**Rationale:** y")), "holds a rationale"),
                (HEAD + modified(DELETION, "#### Scenario: New one\n" + STEPS), "carries no operation"),
                (HEAD + modified(DELETION), "changes nothing"),
                (HEAD + modified(restate()) + "\n## Nonsense\nx\n", "unknown section '## Nonsense'"),
                (HEAD + modified(restate(creates=REQ2)), "'**Creates:**' does not belong"),
                (HEAD + modified(restate(after="It SHALL x.\n\n**Before:** y")), "'**Before:**' stands after"),
                (HEAD + modified(restate()) + modified(DELETION), "appears more than once")):
            with self.subTest(said):
                self.living()
                self.change("c", delta)
                self.refuses("validate", "c", says=(said, "does not fit"))

    def test_added_requirement_needs_statement_and_scenario(self):
        self.rejects(HEAD + "## ADDED Requirements\n\n" + op("### Requirement: Thin", 1, creates=ident("REQ", 5), body="Something happens."),
                     "no normative statement", "has no scenario", count=2)

    def test_operation_that_lacks_what_completing_adds_is_reported(self):
        complete = HEAD + modified(restate())
        for line, said in ((" [DELTA-000000000001]", "its ID"), ("**Target:** REQ-000000000002\n", "Target"),
                           ("**Before:**\n> " + STATEMENT, "Before")):
            self.assertEqual(complete.count(line), 1)
            self.rejects(complete.replace(line, ""), "MODIFIED requirement 'Club deletion'", "It lacks", said)
        self.rejects(RESTORATION.replace("**Creates:** REQ-000000000101\n", ""), "Creates")

    def test_identity_that_is_not_valid(self):
        good = HEAD + modified(restate())
        for bad, said in (("REQ-00000000002", "not a well-formed ID"), ("SCN-000000000002", "the ID of a scenario"),
                          ("[REQ-000000000002]", "written with brackets")):
            self.rejects(good.replace("**Target:** REQ-000000000002", "**Target:** " + bad), "[DELTA-000000000001]", bad, said)
        for bad, said in (("REQ-00000000101", "not a well-formed ID"), ("SPEC-000000000101", "the ID of a specification")):
            self.rejects(RESTORATION.replace("**Creates:** REQ-000000000101", "**Creates:** " + bad), "[DELTA-000000000101]", said)
        self.rejects(good.replace("[DELTA-000000000001]", "[DELTA-00000000001]"), "holds a malformed ID", count=1)
        # The element is there, and holds an ID of the wrong kind.
        self.rejects(HEAD + modified(op("### Requirement: Rule", 1, ident("SCN", 8), before="x", after="It SHALL y.")), "SCN-000000000008",
                     other=OTHER_SPEC.replace("[REQ-000000000009]", "[SCN-000000000008]"))

    def test_starting_point_that_no_longer_matches(self):
        self.rejects(HEAD + modified(restate(before="The system SHALL allow an owner of a club to delete it, after a warning.")),
                     "requirement 'Club deletion' [REQ-000000000002]", "Before:\n", "| The system SHALL allow an owner of a club to delete it, after a warning.",
                     "the specification:\n", "| " + STATEMENT.strip())

    def test_starting_point_that_differs_by_a_space_nobody_sees(self):
        self.rejects(HEAD + modified(restate()), "line 1, column 68: Before has the end of the line, the specification has a space",
                     living=LIVING.replace(STATEMENT, STATEMENT.rstrip("\n") + " \n"))

    def test_scenario_changed_under_a_requirement_that_is_removed(self):
        self.rejects(HEAD + "## REMOVED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before=self.BODY2, reason="x"),
                     "is not what is there now", living=LIVING.replace("the club and its data are removed", "the club is gone"))
        self.rejects(HEAD + "## REMOVED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before=self.BODY2, reason="x"),
                     "is not what is there now", living=LIVING + "\n#### Scenario: Later [SCN-000000000003]\n" + STEPS)

    def test_rationale_that_is_there_already(self):
        self.rejects(HEAD + modified(DELETION, op("#### ADDED Rationale", 1, REQ2, after="New.")), "has a rationale already", "| A club belongs to the people who run it.")

    def test_rationale_that_is_not_there(self):
        self.rejects(HEAD + modified("### Requirement: Club archiving [REQ-000000000001]\n\n", op("#### MODIFIED Rationale", 1, REQ1, before="Old.", after="New.")),
                     "has no rationale", "| Old.")

    def test_two_operations_on_the_same_content(self):
        steps = "- **WHEN** an owner of the club deletes it\n- **THEN** the club and its data are removed"
        change = op("#### MODIFIED Scenario: Owner deletes a club", 1, SCN2, before=steps, after=STEPS)
        self.rejects(HEAD + modified(DELETION, change, change.replace("0001]", "0002]")), "alter the same content: the steps of scenario 'Owner deletes a club'")
        rename = op("#### RENAMED Scenario: Owner deletes a club", 3, SCN2, before="Owner deletes a club", after="Gone")
        self.rejects(HEAD + modified(DELETION, rename, rename.replace("0003]", "0004]")), "the name of")
        self.rejects(HEAD + modified(DELETION, *(op("#### %s Rationale" % v, n, REQ2, before="A club belongs to the people who run it.", **{w: "x"})
                                                 for v, n, w in (("MODIFIED", 1, "after"), ("REMOVED", 2, "reason")))), "the rationale of")
        self.living()
        self.change("c", HEAD + modified(DELETION, change, rename))
        self.fits()

    def test_same_content_in_two_deltas_of_the_change(self):
        self.living()
        self.change("c", HEAD + modified(restate(1)))
        self.write("changes/c/specs/copy.md", HEAD + modified(restate(2)))
        self.refuses("validate", "c", says="alter the same content: the statement of")

    def test_place_that_is_taken(self):
        self.rejects(new_spec(200), "a specification stands at specs/clubs/lifecycle.md already: 'Club lifecycle' [SPEC-000000000001]")

    def test_new_specification_takes_only_additions(self):
        self.rejects(new_spec(200) + "\n" + modified(restate()), "only '## ADDED Requirements' is possible", cap="new.md")

    LIST = "**References:**\n- [REQ-000000000009]"

    def test_references_list_in_the_wrong_place(self):
        steps = "- **WHEN** an owner of the club deletes it\n- **THEN** the club and its data are removed"
        purpose = "How a club is archived and deleted, and who may do it."
        rationale = "A club belongs to the people who run it."
        for delta, who, place in (
                (HEAD + modified(DELETION, op("#### MODIFIED Rationale", 1, REQ2, before=rationale, after="Why.\n\n" + self.LIST)), "MODIFIED rationale", "in the rationale"),
                (HEAD + modified(DELETION, op("#### MODIFIED Scenario: Owner deletes a club", 1, SCN2, before=steps, after=STEPS + "\n" + self.LIST)), "MODIFIED scenario", "in the scenario"),
                (HEAD + op("## MODIFIED Purpose", 1, SPEC1, before=purpose, after="New.\n\n" + self.LIST), "MODIFIED Purpose", "in the Purpose"),
                (HEAD + modified(restate(after=self.LIST + "\n\nIt SHALL x.")), "MODIFIED requirement", "before the statement"),
                (HEAD + modified(restate(after="It SHALL x.\n\n" + self.LIST + "\n\nAnd it SHALL y.")), "MODIFIED requirement", "inside the statement"),
                (RESTORATION.replace("#### Scenario: Owner", "**Rationale:** Why.\n\n" + self.LIST + "\n\n#### Scenario: Owner"), "ADDED requirement", "in the rationale")):
            with self.subTest(place):
                self.rejects(delta, who, "a '**References:**' list stands " + place)

    def test_references_that_are_no_list_or_stand_right(self):
        purpose = "How a club is archived and deleted, and who may do it."
        self.living()
        self.change("c", HEAD + op("## MODIFIED Purpose", 1, SPEC1, before=purpose, after="New, see [REQ-000000000009].")
                    + modified(restate(2, after="It SHALL x, as Rule [REQ-000000000009] says.\n\n" + self.LIST),
                               op("#### MODIFIED Rationale", 3, REQ2, before="A club belongs to the people who run it.", after="See [REQ-000000000009]."),
                               op("#### ADDED Scenario: S", 4, creates=ident("SCN", 5), body="- **WHEN** x\n- **THEN** [REQ-000000000009] holds\n")))
        self.fits()

    def test_list_in_the_wrong_place_that_was_there_before(self):
        self.living(LIVING.replace("the club transitions to `Archived`\n", "the club transitions to `Archived`\n\n" + self.LIST + "\n"))
        self.change("c", HEAD + modified(restate()))
        self.fits()
        self.refuses("validate", says=("specs/" + CAP, "scenario 'Owner archives an active club'", "list stands in the scenario"))


class ProjectedState(Case):
    """Projected state; Dependencies of operations."""

    DEPENDENT = HEAD + modified("### Requirement: Club restoration [REQ-000000000101]\n\n",
                                op("#### ADDED Scenario: Member tries", 301, creates=ident("SCN", 301), body=STEPS))
    OPERATION = DEPENDENT.replace("**Creates:** SCN-000000000301\n", "**Creates:** SCN-000000000301\n**Depends on:** DELTA-000000000101\n")
    BOTH = RESTORED + "\n#### Scenario: Member tries [SCN-000000000301]\n" + STEPS

    def setUp(self):
        super().setUp()
        self.living()
        self.change("first", RESTORATION)

    def test_declared_prerequisite_counts(self):
        self.change("c", self.DEPENDENT, depends=["`first`"])
        self.fits()
        self.assertEqual(self.projection(), self.BOTH)

    def test_dependency_that_stands_only_at_an_operation(self):
        self.assertNotEqual(self.OPERATION, self.DEPENDENT)
        self.change("c", self.OPERATION)
        self.fits()
        self.assertEqual(self.projection(), self.BOTH)
        self.refuses("consolidate", "c", says="still depends on first")

    def test_undeclared_pending_change_does_not_count(self):
        self.change("c", self.DEPENDENT)
        self.refuses("validate", "c", says=("'REQ-000000000101' is not established", "ADDED requirement 'Club restoration' [DELTA-000000000101]",
                                            "pending change 'first'"))

    def test_living_only_ignores_the_prerequisite(self):
        self.change("c", self.DEPENDENT, depends=["first"])
        self.refuses("validate", "c", "--living", says="does not fit the living specifications")

    def test_prerequisites_of_prerequisites_come_first(self):
        self.change("second", self.DEPENDENT, depends=["first"])
        self.change("c", HEAD + modified("### Requirement: Club restoration [REQ-000000000101]\n\n",
                                         op("#### RENAMED Scenario: Member tries", 401, ident("SCN", 301), depends=ident("DELTA", 301),
                                            before="Member tries", after="Member is refused")))
        self.fits()

    def test_cycle_of_a_declared_and_a_derived_dependency(self):
        self.change("first", RESTORATION, depends=["c"])
        self.change("c", self.OPERATION)
        for change in ("c", "first"):
            out = self.refuses("validate", change, says=("form a cycle", "cannot be validated"))
            self.assertRegex(out, "first -> c -> first|c -> first -> c")

    def test_prerequisite_whose_delta_does_not_fit(self):
        self.change("first", RESTORATION.replace("[SPEC-000000000001]", "[SPEC-000000000077]"))
        self.change("c", self.DEPENDENT, depends=["first"])
        self.refuses("validate", "c", says=("no projected state", "prerequisite 'first' does not fit"))

    def test_prerequisite_without_a_folder(self):
        self.change("c", RESTORATION, depends=["`gone-change`"])
        self.refuses("validate", "c", says=("depends on 'gone-change', which is not in changes/", "cannot be validated"))

    def test_named_operation_that_is_gone(self):
        self.change("c", HEAD + modified(restate(depends=ident("DELTA", 777))))
        self.refuses("validate", "c", says=("DELTA-000000000777", "which no pending change holds",
                                            "its target 'REQ-000000000002' is in specs/, and its Before matches"))
        self.refuses("consolidate", "c", says="still depends on DELTA-000000000777")
        self.change("c", HEAD + modified(restate(before="The system SHALL y.", depends=ident("DELTA", 777))))
        self.refuses("validate", "c", says="and its Before does not match")
        self.change("c", HEAD + modified(op("### Requirement: X", 1, ident("REQ", 101), depends=ident("DELTA", 777), before="x", after="It SHALL y.")))
        self.refuses("validate", "c", says="its target 'REQ-000000000101' is not in specs/")

    def test_operation_of_the_same_change(self):
        self.change("c", HEAD + modified(restate(1, depends=ident("DELTA", 2)),
                                         op("#### RENAMED Scenario: Owner deletes a club", 2, SCN2, before="Owner deletes a club", after="Gone")))
        self.refuses("validate", "c", says="depends on 'DELTA-000000000002' is an operation of the same change")

    def test_dependency_that_is_not_valid(self):
        for value, said in (("DELTA-00000000101", "not a well-formed ID"), ("REQ-000000000101", "the ID of a requirement")):
            self.change("c", self.OPERATION.replace("DELTA-000000000101", value), depends=["first"])
            self.refuses("validate", "c", says=("depends on '%s'" % value, said))
        self.change("copy", RESTORATION.replace("000000000101]", "000000000102]", 0))
        self.change("c", self.OPERATION, depends=["first"])
        self.refuses("validate", "c", says=("is the ID of more than one operation", "changes/copy", "changes/first"))

    def test_nothing_is_written(self):
        self.change("c", self.DEPENDENT, depends=["first"])
        self.fits("project", "c")
        out = self.fits("project", "c", "--base")
        self.assertIn(RESTORED, out)


class References(Case):
    """Requirement: References."""

    def judge(self, delta, *says, living=LIVING, other=OTHER_SPEC, fits=False):
        self.living(living, other)
        self.change("c", delta)
        return self.fits() if fits else self.refuses("validate", "c", says=says)

    def test_unknown_id(self):
        self.judge(HEAD + modified(restate(after="It SHALL x as [REQ-000000000077] says.")), "[DELTA-000000000001]", "'REQ-000000000077' leads to nothing")

    def test_id_in_code_is_text(self):
        for text in ("It SHALL x, `[REQ-000000000077]`.", "It SHALL x, ``a ` [REQ-000000000077]``.", "It SHALL x.\n\n```\n[REQ-000000000077]\n```",
                     "It SHALL x.\n\n    [REQ-000000000077]\n", "It SHALL [x](REQ-000000000077).", "It SHALL [HTTP-503] and [REQ] and REQ-000000000077.",
                     "It SHALL x `over\ntwo lines [REQ-000000000077]`."):
            with self.subTest(text):
                self.judge(HEAD + modified(restate(after=text)), fits=True)

    def test_id_beside_code_is_a_reference(self):
        for text in ("It SHALL `x` [REQ-000000000077] `y`.", "It SHALL x:\n\n- a ` alone\n- [REQ-000000000077] and ` again",
                     "It SHALL x:\n\n- a\n\n    [REQ-000000000077]"):
            with self.subTest(text):
                self.judge(HEAD + modified(restate(after=text)), "leads to nothing")

    def test_id_inside_a_starting_point(self):
        statement = "The system SHALL x as [REQ-000000000077] says.\n"
        self.judge(HEAD + modified(restate(before=statement, after="It SHALL x.")), living=LIVING.replace(STATEMENT, statement), fits=True)
        self.assertIn("REFERRED TO IN\n  specs/clubs/lifecycle.md: statement of requirement 'Club deletion' [REQ-000000000002]\n\n",
                      self.run_tool("related", ident("REQ", 77))[1])

    def test_reference_that_is_not_valid(self):
        for value, said in (("REQ-00000000009", "not a well-formed ID"), ("DELTA-000000000001", "the ID of an operation")):
            self.judge(HEAD + modified(restate(after="It SHALL x as [%s] says." % value)), said)
        self.write("specs/copy.md", OTHER_SPEC.replace("SPEC-000000000009", "SPEC-000000000008").replace("SCN-000000000009", "SCN-000000000008"))
        self.judge(HEAD + modified(restate(after="It SHALL x as [REQ-000000000009] says.")), "more than one element", "in specs/other.md", "in specs/copy.md")
        os.remove(os.path.join(self.root, "specs", "copy.md"))
        self.judge(HEAD + modified(restate(after="It SHALL x as [SCN-000000000008] says.")), "of the wrong kind for the element that holds it",
                   other=OTHER_SPEC.replace("[REQ-000000000009]", "[SCN-000000000008]"))

    REMOVAL = "## REMOVED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before=Validation.BODY2, reason="%s")

    def test_reason_of_a_removal(self):
        for ident_, note in ((REQ2, "its own target"), (SCN2, "removed with it"), (ident("REQ", 101), "a replacement of the same change"),
                             (ident("REQ", 9), "something that stays")):
            with self.subTest(note):
                self.judge(RESTORATION + "\n" + self.REMOVAL % ("see [%s]" % ident_), fits=True)
        for bad, said in ((ident("REQ", 77), "leads to nothing"), ("REQ-7", "not a well-formed ID"), (ident("DELTA", 1), "the ID of an operation")):
            self.judge(RESTORATION + "\n" + self.REMOVAL % ("see [%s]" % bad), "in its reason", said)

    def test_element_of_a_pending_change_that_is_not_depended_on(self):
        self.change("first", RESTORATION)
        for delta in (HEAD + modified(restate(after="It SHALL x as [REQ-000000000101] says.")), HEAD + self.REMOVAL % "see [REQ-000000000101]"):
            self.judge(delta, "'REQ-000000000101' is not established", "[DELTA-000000000101] of the pending change 'first'")
            self.assertNotIn("Depends on", self.read("changes/c/specs/" + CAP))
        self.change("c", HEAD + self.REMOVAL % "see [REQ-000000000101]", depends=["first"])
        self.fits()

    def test_reference_that_stays_and_leads_to_something_removed(self):
        other = OTHER_SPEC.replace("SHALL do x.", "SHALL do x as [REQ-000000000002] says.")
        self.judge(HEAD + self.REMOVAL % "x", "the change removes requirement 'Club deletion' [REQ-000000000002]",
                   "specs/other.md still refers to it: statement of requirement 'Rule' [REQ-000000000009]", other=other)
        self.refuses("consolidate", "c")
        # The same change settles it.
        self.write("changes/c/specs/" + OTHER, "# Other [SPEC-000000000009]\n\n" + modified(op(
            "### Requirement: Rule", 5, ident("REQ", 9), before="The system SHALL do x as [REQ-000000000002] says.", after="The system SHALL do x.")))
        self.fits()

    def test_reference_to_nothing_that_was_there_before(self):
        self.judge(RESTORATION, other=OTHER_SPEC.replace("SHALL do x.", "SHALL do x as [REQ-000000000077] says."), fits=True)
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)

    def test_listing_references(self):
        self.living(LIVING.replace("**Rationale:** A club", "**Rationale:** See Rule [REQ-000000000009]. A club"),
                    OTHER_SPEC.replace("- **THEN** y", "- **THEN** [REQ-000000000001] holds"))
        self.change("c", HEAD + modified(op("### Requirement: Club archiving", 1, REQ1, before="The system SHALL allow an owner of a club to archive it. [REQ-000000000009]",
                                            after="It SHALL x as [REQ-000000000009] says.")))
        self.write("changes/c/design.md", "# d\n\nBuilt on REQ-000000000009.\n")
        out = self.fits("related", ident("REQ", 9))
        head, rest = out.split("\nREFERRED TO IN\n")
        to, frm = rest.split("\nREFERS TO\n")
        self.assertEqual(head, "requirement 'Rule' [REQ-000000000009] in specs/other.md\n")
        self.assertEqual(to, "  specs/clubs/lifecycle.md: rationale of requirement 'Club deletion' [REQ-000000000002]\n"
                             "  changes/c/specs/clubs/lifecycle.md: statement of MODIFIED requirement 'Club archiving' [DELTA-000000000001]\n")
        self.assertIn("  requirement 'Club archiving' [REQ-000000000001] in specs/clubs/lifecycle.md  (specs/other.md: scenario of scenario 'Case'", frm)
        self.assertIn("changes/c/design.md:3  | Built on REQ-000000000009.", frm)
        self.assertIn("no pending change holds", self.run_tool("related", ident("REQ", 77))[1])
        self.assertIn("introduced by ADDED requirement 'Club restoration'", (self.change("d", RESTORATION), self.fits("related", ident("REQ", 101)))[1])


class Consolidation(Case):
    """Requirement: Consolidation, for an ordinary change."""

    def setUp(self):
        super().setUp()
        self.living()

    def test_carries_out_every_operation_and_nothing_else(self):
        self.change("c", RESTORATION)
        before = self.tree()
        code, out = self.run_tool("consolidate", "c")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.read("specs/" + CAP), RESTORED)
        after = self.tree()
        self.assertEqual({p for p in set(before) | set(after) if before.get(p) != after.get(p)}, {"specs/" + CAP})

    def test_refused_while_a_prerequisite_is_declared(self):
        self.change("c", RESTORATION, depends=["something-else"])
        self.refuses("consolidate", "c", says="still depends on something-else")
        self.change("d", depends=["something-else"])
        self.refuses("consolidate", "d", says="still depends on something-else")

    def test_one_delta_that_does_not_fit_stops_all_of_it(self):
        self.change("c", RESTORATION)
        self.write("changes/c/specs/" + OTHER, REMOVE_OTHER.replace("Something else.", "Something."))
        self.refuses("consolidate", "c", says="Nothing was changed")

    def test_new_and_removed_specification(self):
        self.change("c", new_spec(200), cap="billing/fees.md")
        self.write("changes/c/specs/" + OTHER, REMOVE_OTHER)
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
        self.assertEqual(self.read("specs/billing/fees.md"), new_spec_file(200))
        self.assertFalse(self.exists("specs/" + OTHER))

    def test_dry_run_changes_nothing(self):
        self.change("c", RESTORATION)
        self.assertIn("would be changed: specs/" + CAP, self.fits("consolidate", "c", "--dry-run"))

    def test_identical_specification_at_the_path_is_refused_for_an_ordinary_change(self):
        self.change("c", new_spec(200), cap="billing/fees.md")
        self.write("specs/billing/fees.md", new_spec_file(200))
        self.refuses("consolidate", "c", says="a specification stands at specs/billing/fees.md already")


class Assigning(Case):
    """Requirement: Assigning identities and starting points."""

    def filled_out(self, text):
        """The completed delta with everything the script filled in taken out again."""
        text = without_ids(text)
        text = re.sub(r"\n\*\*(?:Creates|Target):\*\*[^\n]*(?:\n(?=\n))?", "", text)
        text = re.sub(r"\n\*\*Before:\*\*[^\n]*(?:\n>[^\n]*)*\n", "", text)
        return text

    def squeezed(self, text):
        return [l for l in text.split("\n") if l.strip()]

    def test_draft_with_every_row_is_completed(self):
        self.living()
        self.change("c", DRAFT)
        self.write("changes/c/specs/billing/fees.md", without_ids(re.sub(r"\*\*Creates:\*\*.*\n", "", new_spec(200))))
        self.write("changes/c/specs/" + OTHER, "## REMOVED Specification\n**Reason:** gone\n\n## REMOVED Requirements\n\n### Requirement: Rule\n**Reason:** gone\n")
        self.write("specs/third.md", OTHER_SPEC.replace("000000000009", "000000000008").replace("- **THEN** y\n", "- **THEN** y\n\n#### Scenario: More [SCN-000000000007]\n" + STEPS)
                   .replace("do x.\n", "do x.\n\n**Rationale:** Old.\n"))
        third = "## MODIFIED Requirements\n\n### Requirement: Rule\n\n#### REMOVED Rationale\n**Reason:** gone\n\n#### REMOVED Scenario: More\n**Reason:** gone\n"
        self.write("changes/c/specs/third.md", third)
        drafts = {cap: self.read("changes/c/specs/" + cap) for cap in (CAP, "billing/fees.md", OTHER, "third.md")}
        specs = {p: h for p, h in self.tree().items() if p.startswith("specs/")}
        code, out = self.run_tool("assign", "c")
        self.assertEqual(code, 0, out)
        self.fits()
        self.assertEqual({p: h for p, h in self.tree().items() if p.startswith("specs/")}, specs)
        for cap, draft in drafts.items():
            completed = self.read("changes/c/specs/" + cap)
            self.assertNotEqual(completed, draft)
            title = [] if cap == "billing/fees.md" else [{CAP: "# Club lifecycle"}.get(cap, "# Other")]
            self.assertEqual(self.squeezed(self.filled_out(completed)), title + self.squeezed(draft), cap)
        completed = self.read("changes/c/specs/" + CAP)
        for expected in ("# Club lifecycle [SPEC-000000000001]\n\n## RENAMED Specification [DELTA-", "**Target:** SPEC-000000000001\n\n**Before:** Club lifecycle\n\n**After:** Clubs",
                         "**Before:** How a club is archived", "### Requirement: Club archiving [REQ-000000000001]\n",
                         "**Target:** SCN-000000000001\n\n**Before:**\n> - **WHEN** an owner of the club archives an `Active` club\n> - **THEN**",
                         "**Target:** REQ-000000000002\n\n**Before:** " + STATEMENT, "**Before:** A club belongs to the people who run it.\n",
                         "**Before:** Club deletion\n\n**After:** Club removal"):
            self.assertIn(expected, completed)
        self.assertRegex(completed, r"### Requirement: Club restoration \[DELTA-\w{12}\]\n\*\*Creates:\*\* REQ-\w{12}\n\nThe system SHALL")
        self.assertRegex(completed, r"#### ADDED Scenario: Archived club \[DELTA-\w{12}\]\n\*\*Creates:\*\* SCN-\w{12}\n\n- \*\*WHEN")
        self.assertRegex(completed, r"#### ADDED Rationale \[DELTA-\w{12}\]\n\*\*Target:\*\* REQ-000000000001\n\n\*\*After:\*\* Seasons end")
        ids = re.findall(r"\[(DELTA-\w{12})\]", "".join(self.read("changes/c/specs/" + cap) for cap in drafts))
        self.assertEqual(len(ids), len(set(ids)))
        for i in ids:
            self.assertIn(i, out)

    def test_run_again_changes_nothing(self):
        self.living()
        self.change("c", DRAFT)
        self.assertEqual(self.run_tool("assign", "c")[0], 0)
        self.assertIn("complete already", self.fits("assign", "c"))
        self.living(LIVING.replace(STATEMENT, "The system SHALL allow an owner to delete it after a warning.\n"))
        self.refuses("assign", "c", says=("complete already", "is not what is there now", "after a warning"))

    def test_extended_delta_gets_only_the_new_parts(self):
        self.living()
        complete = HEAD + modified(restate(), op("#### ADDED Scenario: S", 2, creates=ident("SCN", 5), body=STEPS))
        self.change("c", complete + "#### RENAMED Scenario: Owner deletes a club\n**After:** Gone\n")
        self.assertEqual(self.run_tool("assign", "c")[0], 0)
        text = self.read("changes/c/specs/" + CAP)
        self.assertTrue(text.startswith(complete))
        self.assertRegex(text[len(complete):], r"^#### RENAMED Scenario: Owner deletes a club \[DELTA-\w{12}\]\n\*\*Target:\*\* SCN-000000000002\n\n"
                                               r"\*\*Before:\*\* Owner deletes a club\n\n\*\*After:\*\* Gone\n$")
        self.fits()

    def test_heading_that_was_only_a_place_becomes_an_operation(self):
        self.living()
        self.change("c", HEAD + modified("### Requirement: Club deletion [REQ-000000000002]\n**After:**\nThe system SHALL x.\n\n",
                                         op("#### ADDED Scenario: S", 2, creates=ident("SCN", 5), body=STEPS)))
        self.assertEqual(self.run_tool("assign", "c")[0], 0)
        self.assertRegex(self.read("changes/c/specs/" + CAP), r"### Requirement: Club deletion \[DELTA-\w{12}\]\n\*\*Target:\*\* REQ-000000000002\n")
        self.fits()

    def test_dependency_stays_in_the_metadata(self):
        self.living()
        self.change("first", RESTORATION)
        self.change("c", "## MODIFIED Requirements\n\n### Requirement: Club restoration\n**Depends on:** DELTA-000000000101\n**After:**\nThe system SHALL x.\n")
        self.assertEqual(self.run_tool("assign", "c")[0], 0)
        self.assertRegex(self.read("changes/c/specs/" + CAP), r"\*\*Target:\*\* REQ-000000000101\n\*\*Depends on:\*\* DELTA-000000000101\n\n\*\*Before:\*\*")
        self.fits()

    def test_every_problem_is_reported_and_no_file_is_changed(self):
        self.living(LIVING + "\n### Requirement: Twice [REQ-000000000003]\nIt SHALL x.\n\n#### Scenario: a [SCN-000000000003]\n" + STEPS
                    + "\n### Requirement: Twice [REQ-000000000004]\nIt SHALL x.\n\n#### Scenario: a [SCN-000000000004]\n" + STEPS)
        self.change("c", "## RENAMED Requirements\n\n### Requirement: Twice\n**After:** Once\n")
        self.write("changes/c/specs/" + OTHER, "## RENAMED Requirements\n\n### Requirement: Rule\n**After:** Law\n\n"
                   "## REMOVED Requirements\n\n### Requirement: Nope\n**Reason:** x\n")
        self.refuses("assign", "c", says=("no file was changed", "changes/c/specs/%s, line 3: requirement 'Twice' could mean more than one" % CAP,
                                          "changes/c/specs/other.md, line 8: requirement 'Nope' is not in specs/other.md"))

    def test_name_that_another_pending_change_introduces(self):
        self.living()
        self.change("first", RESTORATION)
        self.change("c", "## RENAMED Requirements\n\n### Requirement: Club restoration\n**After:** X\n")
        self.refuses("assign", "c", says=("[DELTA-000000000101] of the pending change 'first'", "'c' does not depend on that change"))

    def test_target_with_a_damaged_or_ambiguous_id(self):
        rename = "## RENAMED Requirements\n\n### Requirement: Club deletion\n**After:** X\n"
        self.living(LIVING.replace("[REQ-000000000002]", "[REQ-00000000002]"))
        self.change("c", rename)
        self.refuses("assign", "c", says="holds a malformed ID")
        self.living(LIVING, OTHER_SPEC.replace("[REQ-000000000009]", "[REQ-000000000002]"))
        self.refuses("assign", "c", says=("more than one element", "in specs/other.md"))

    def test_starting_point_comes_from_the_prerequisite(self):
        self.living()
        self.change("first", HEAD + modified(restate(1)))
        self.change("c", "## MODIFIED Requirements\n\n### Requirement: Club deletion\n**After:**\nThe system SHALL z.\n", depends=["first"])
        self.assertEqual(self.run_tool("assign", "c")[0], 0)
        text = self.read("changes/c/specs/" + CAP)
        self.assertIn("**Before:** The system SHALL allow an owner to delete an archived club.\n", text)
        self.assertNotIn("at any time", text)

    def test_earlier_delta_that_modifies_stops_the_whole_change(self):
        self.living()
        for earlier in NotInThePresentFormat.EARLIER.values():
            self.change("c", earlier)
            self.write("changes/c/specs/" + OTHER, "## RENAMED Requirements\n\n### Requirement: Rule\n**After:** Law\n")
            self.refuses("assign", "c", says=("changes/c/specs/" + CAP, "earlier format", "no Before is made"))
            self.assertNotIn("Before:**", self.read("changes/c/specs/" + CAP))

    ADDS = "## ADDED Requirements\n\n### Requirement: %s\nThe system SHALL x.\n\n#### Scenario: s\n" + STEPS

    def test_earlier_delta_that_only_adds(self):
        self.living()
        self.change("c", self.ADDS % "New" + "\n## MODIFIED Requirements\n\n### Requirement: Club deletion\n\n#### ADDED Scenario: t\n" + STEPS)
        self.assertEqual(self.run_tool("assign", "c")[0], 0)
        self.fits()
        self.change("c", self.ADDS % "Club deletion")
        self.refuses("assign", "c", says="requirement 'Club deletion' would exist more than once")
        self.change("c", self.ADDS % "New" + "\n## REMOVED Requirements\n\n### Requirement: Club deletion\n**Reason**: x\n")
        self.refuses("assign", "c", says="earlier format")

    def test_new_specification_at_a_place_that_is_taken(self):
        self.living()
        self.change("c", "# New\n\n## Purpose\nx\n\n" + self.ADDS % "New")
        self.refuses("assign", "c", says="a specification stands at specs/%s already" % CAP)
        self.change("c", self.ADDS % "New", cap="nowhere.md")
        os.remove(os.path.join(self.root, "changes/c/specs/" + CAP))
        self.refuses("assign", "c", says="there is no specification at specs/nowhere.md")

    def test_title_that_is_not_the_present_one(self):
        self.living()
        self.change("c", "# Clubs\n\n" + self.ADDS % "New")
        self.refuses("assign", "c", says="## RENAMED Specification")

    FRESH = "## ADDED Requirements\n\n"
    IN_DELETION = "## MODIFIED Requirements\n\n### Requirement: Club deletion [%s]\n\n" % REQ2
    DELETION_DRAFT = "## MODIFIED Requirements\n\n### Requirement: Club deletion\n\n"

    def with_a_sound_delta(self, delta, cap=CAP, living=LIVING):
        """A change of two deltas: this one, and a sound draft that could be completed by itself."""
        shutil.rmtree(os.path.join(self.root, "changes"), ignore_errors=True)
        self.living(living)
        self.change("c", delta, cap=cap)
        self.change("c", "## RENAMED Requirements\n\n### Requirement: Rule\n**After:** Law\n", cap=OTHER)

    def test_what_prevents_completing_changes_no_file_of_the_change(self):
        """Scenario `What prevents completing`: the sound delta beside it is not completed either."""
        rule = self.ADDS.split("\n\n", 1)[1]
        depends = HEAD + self.IN_DELETION + "#### ADDED Scenario: S\n**Depends on:** %s\n\n" + STEPS
        prevents = {
            "malformed": (self.FRESH + "### Requirement: New\nIt does x.\n\n#### Scenario: s\n" + STEPS, "no normative statement"),
            "no element of that name": (self.DELETION_DRAFT.replace("deletion", "nothing") + "#### ADDED Scenario: S\n" + STEPS, "is not in specs/"),
            "nothing to start from": ("## MODIFIED Requirements\n\n### Requirement: Club archiving\n\n#### MODIFIED Rationale\n**After:** x\n", "has none"),
            "another title": ("# Clubs\n\n" + self.ADDS % "New", "is not that of specs/"),
            "prerequisite that is not there": (depends % ident("DELTA", 77), "which no pending change holds"),
            "dependency on a malformed ID": (depends % "DELTA-77", "DELTA-77"),
            "assigned ID that is established": (HEAD + self.FRESH + "### Requirement: New\n**Creates:** %s\n\nIt SHALL x.\n\n#### Scenario: s\n%s" % (REQ1, STEPS),
                                                "is already established"),
            "place that is taken": ("# New\n\n## Purpose\nx\n\n" + self.ADDS % "New", "stands at specs/%s already" % CAP),
            "requirement name that is taken": (self.ADDS % "Club deletion", "requirement 'Club deletion' would exist more than once"),
            "requirement added twice": (self.ADDS % "New" + "\n" + rule % "New", "requirement 'New' would exist more than once"),
            "scenario name that is taken": (self.DELETION_DRAFT + "#### ADDED Scenario: Owner deletes a club\n" + STEPS,
                                            "scenario 'Owner deletes a club' would exist more than once"),
        }
        for what, (delta, says) in prevents.items():
            with self.subTest(what):
                self.with_a_sound_delta(delta)
                self.refuses("assign", "c", says=("Not completed: no file was changed", says))

    def test_completed_and_not_fitting_is_written_and_reported(self):
        """Scenario `Completed and not fitting`: completed, reported as not fitting, and not consolidated."""
        twice = "# New\n\n## Purpose\nx\n\n" + self.ADDS % "New" + "\n"
        steps = "#### MODIFIED Scenario: Owner deletes a club\n**After:**\n" + STEPS + "\n"
        remains = {
            "starting point that no longer matches": (HEAD + self.IN_DELETION + op("#### MODIFIED Scenario: Owner deletes a club", 1, SCN2, before="old", after=STEPS)
                                                      + "#### ADDED Scenario: S\n" + STEPS, "is not what is there now"),
            "rationale that is there": (self.DELETION_DRAFT + "#### ADDED Rationale\n**After:** x\n", "has a rationale already"),
            "reference to nothing": ((self.ADDS % "New").replace("SHALL x", "SHALL x [REQ-000000000077]"), "leads to nothing"),
            "reference that is malformed": ((self.ADDS % "New").replace("SHALL x", "SHALL x [REQ-77]"), "REQ-77"),
            "contradiction": (self.DELETION_DRAFT + "#### ADDED Scenario: S\n" + STEPS + "\n## REMOVED Requirements\n\n### Requirement: Club deletion\n**Reason:** x\n",
                              "is removed and also"),
            "the same content twice": (self.DELETION_DRAFT + steps + steps, "alter the same content"),
            "no scenario left": (self.DELETION_DRAFT + "#### REMOVED Scenario: Owner deletes a club\n**Reason:** x\n", "has no scenario left"),
            "incomplete removal": ("## REMOVED Specification\n**Reason:** x\n", "does not list requirement"),
            "requirement twice in a new specification": (twice + (self.ADDS % "New").split("\n\n", 1)[1], "requirement 'New' exists more than once", "new.md"),
            "scenario twice in a new specification": (twice + "#### Scenario: s\n" + STEPS, "scenario 's' exists more than once", "new.md"),
            "fault that was there before": (self.DELETION_DRAFT + "#### ADDED Scenario: S\n" + STEPS, "unexpected heading '### Notes'", CAP, LIVING + "\n### Notes\nx\n"),
        }
        for what, (delta, says, *more) in remains.items():
            with self.subTest(what):
                cap = more[0] if more else CAP
                self.with_a_sound_delta(delta, cap, *more[1:])
                specs = {p: h for p, h in self.tree().items() if not p.startswith("changes/c/specs/")}
                code, out = self.run_tool("assign", "c")
                self.assertEqual(code, 1, out)
                for text in ("completed: changes/c/specs/" + cap, "completed: changes/c/specs/" + OTHER, "are complete and do not fit yet", says):
                    self.assertIn(text, out)
                self.assertNotIn("Not completed", out)
                self.assertIn("[DELTA-", self.read("changes/c/specs/" + OTHER))
                self.assertEqual({p: h for p, h in self.tree().items() if not p.startswith("changes/c/specs/")}, specs)
                self.refuses("validate", "c", says=says)
                self.refuses("consolidate", "c", says=says)

    def test_report_of_a_completed_change_that_fits(self):
        """Scenario `What the report on completing says`: success means complete and fitting, and changes no specification."""
        self.with_a_sound_delta(self.ADDS % "New")
        specs = {p: h for p, h in self.tree().items() if p.startswith("specs/")}
        code, out = self.run_tool("assign", "c")
        self.assertEqual(code, 0, out)
        for cap in (CAP, OTHER):
            self.assertIn("completed: changes/c/specs/" + cap, out)
        self.assertNotIn("do not fit", out)
        self.assertEqual({p: h for p, h in self.tree().items() if p.startswith("specs/")}, specs)
        self.assertIn("No file was changed", self.fits("assign", "c"))
        self.fits()

    def test_windows_line_endings_are_kept(self):
        self.living()
        self.change("c", DRAFT.replace("\n", "\r\n"))
        self.assertEqual(self.run_tool("assign", "c")[0], 0)
        text = self.read("changes/c/specs/" + CAP)
        self.assertEqual(text.count("\n"), text.count("\r\n"))
        self.fits()

    def test_writing_that_fails_puts_every_delta_back(self):
        self.living()
        self.change("c", DRAFT)
        self.write("changes/c/specs/" + OTHER, "## RENAMED Requirements\n\n### Requirement: Rule\n**After:** Law\n")
        before, real, calls = self.tree(), os.replace, []
        self.addCleanup(setattr, os, "replace", real)

        def failing(a, b):
            calls.append(b)
            if len(calls) == 2:
                raise KeyboardInterrupt
            return real(a, b)
        os.replace = failing
        self.assertEqual(self.run_tool("assign", "c")[0], 1)
        self.assertEqual(self.tree(), before)

    def test_renewing_one_starting_point(self):
        self.living()
        steps = "- **WHEN** old\n- **THEN** old"
        self.change("c", HEAD + modified(restate(1, before="The system SHALL y."), op("#### MODIFIED Scenario: Owner deletes a club", 2, SCN2, before=steps, after=STEPS)))
        before = self.read("changes/c/specs/" + CAP)
        code, out = self.run_tool("assign", "c", "--renew", ident("DELTA", 1))
        self.assertEqual(code, 0, out)
        self.assertEqual(self.read("changes/c/specs/" + CAP), before.replace("**Before:**\n> The system SHALL y.\n", "**Before:** " + STATEMENT))
        self.assertIn("| The system SHALL y.", out)
        self.assertIn("| " + STATEMENT.strip(), out)
        self.assertIn("is what the specification holds now", self.fits("assign", "c", "--renew", ident("DELTA", 1)))
        self.refuses("assign", "c", "--renew", ident("DELTA", 77), code=2)

    def test_what_cannot_be_combined(self):
        self.living()
        self.change("c", DRAFT)
        self.refuses("assign", code=2)
        self.refuses("assign", "c", "--living", code=2)
        self.refuses("validate", "--living", code=2)


class WholeCollection(Case):
    """Requirement: Checking the whole collection. Exactly one fault in two specifications and two changes."""

    def setUp(self):
        super().setUp()
        self.living()
        self.change("a", RESTORATION)
        self.change("b", new_spec(200), cap="billing/fees.md")

    def faults(self, *says, count=1):
        out = self.refuses("validate", says=says)
        self.assertIn("%d fault(s)" % count, out)
        return out

    def test_without_a_fault(self):
        self.assertIn("No fault found in 2 specification(s) and 2 pending change(s)", self.fits("validate"))

    def test_missing_id(self):
        self.living(other=OTHER_SPEC.replace(" [SCN-000000000009]", ""))
        out = self.faults("specs/other.md", "scenario 'Case' of 'Rule'", "Waiting", "neither fitting nor not fitting: a, b")
        self.assertNotIn("changes/", out)
        self.assertNotIn("specs/" + CAP, out)

    def test_earlier_format(self):
        self.living(other=without_ids(OTHER_SPEC))
        self.change("b", NotInThePresentFormat.EARLIER["'**Reason**:'"], cap="billing/fees.md")
        self.faults("specs/other.md: is in the earlier format", "changes/b/specs/billing/fees.md: it is written in the earlier format", count=2)
        self.living()
        self.faults("earlier format")

    def test_damaged_ids(self):
        for bad in ("[REQ-00000000009]", "[SCN-000000000019]", "[000000000009]"):
            self.living(other=OTHER_SPEC.replace("[REQ-000000000009]", bad))
            self.faults("specs/other.md: the heading of requirement 'Rule' holds", bad)
            self.fits("validate", "a")

    def test_two_elements_with_the_same_id(self):
        self.living(other=OTHER_SPEC.replace("[REQ-000000000009]", "[REQ-000000000002]"))
        self.faults("'REQ-000000000002' is held by more than one element", "in specs/other.md", "in specs/" + CAP)

    def test_reference_to_nothing(self):
        self.living(other=OTHER_SPEC.replace("do x.", "do x [REQ-000000000077]."))
        self.faults("specs/other.md: statement of requirement 'Rule' [REQ-000000000009]", "'REQ-000000000077' leads to nothing")
        self.living(other=OTHER_SPEC.replace("do x.", "do x [REQ-000000000101]."))
        self.faults("leads to nothing", "ADDED requirement 'Club restoration' [DELTA-000000000101] of the pending change 'a' introduces it")

    ANOTHER = "\n### Requirement: %s [REQ-000000000011]\nIt SHALL x.\n\n#### Scenario: Case [SCN-000000000011]\n" + STEPS

    def test_name_that_exists_twice(self):
        self.living(other=OTHER_SPEC + self.ANOTHER % "Rule")
        self.faults("specs/other.md: requirement 'Rule' exists more than once")
        self.living(other=OTHER_SPEC + "\n#### Scenario: Case [SCN-000000000011]\n" + STEPS)
        self.faults("specs/other.md: requirement 'Rule': scenario 'Case' exists more than once")

    def test_same_name_elsewhere_is_no_fault(self):
        self.living(other=OTHER_SPEC + (self.ANOTHER % "Club deletion"))     # another specification, and another requirement for 'Case'
        self.fits("validate")

    def test_heading_that_is_out_of_place(self):
        self.living(other=OTHER_SPEC + "\n### Notes\nx\n")
        self.faults("specs/other.md: unexpected heading '### Notes' among the requirements")
        self.living(other=OTHER_SPEC + "\n#### Notes\nx\n")
        self.faults("specs/other.md: requirement 'Rule", "unexpected heading '#### Notes'")

    def test_further_section_and_code_block_are_not_out_of_place(self):
        for more in ("\n## Notes\n\n### More\nx\n", "\n```\n### Notes\n#### Notes\n```\n"):
            self.living(other=OTHER_SPEC + more)
            self.fits("validate")

    def test_pending_change_that_does_not_fit(self):
        self.change("b", new_spec(200, text="The system SHALL x [REQ-000000000077]."), cap="billing/fees.md")
        self.faults("changes/b/specs/billing/fees.md: ADDED requirement", "leads to nothing")

    def test_introduced_and_already_established(self):
        self.write("specs/moved.md", new_spec_file(200))
        self.faults("changes/b/specs/billing/fees.md: ", "'REQ-000000000200' is assigned to the requirement 'Fees rule' and is already established", "in specs/moved.md", count=3)

    def test_introduced_by_two_changes(self):
        self.change("b", new_spec(200).replace("SCN-000000000200", "SCN-000000000101"), cap="billing/fees.md")
        self.faults("'SCN-000000000101' is introduced more than once", "changes/a/", "changes/b/")

    def test_references_list_in_the_wrong_place(self):
        for old, new, place in (("- **THEN** y", "- **THEN** y\n\n**References:** [REQ-000000000001]", "scenario 'Case'"),
                                ("Something else.", "Something else.\n\n**References:**\n- [REQ-000000000001]", "the Purpose"),
                                ("do x.", "do x.\n\n**Rationale:** z\n\n**References:** [REQ-000000000001]", "rationale of requirement 'Rule'")):
            self.living(other=OTHER_SPEC.replace(old, new))
            self.faults("specs/other.md", place, "'**References:**' list stands in")


class RelatedChanges(Case):
    """Requirement: Related changes."""

    PURGE = new_spec(500, "Purge", "The system SHALL remove an `Active` club after a warning.").replace("- **THEN** y", "- **THEN** the club is deleted")

    def project(self):
        self.living()
        self.change("first", RESTORATION + "\n" + modified(restate(), op("#### ADDED Scenario: Owner tries to delete", 2, creates=ident("SCN", 5), body=STEPS)))
        self.change("second", ProjectedState.DEPENDENT, depends=["first"])
        self.change("purge", self.PURGE, cap="clubs/inactivity.md")
        self.write("changes/purge/tasks.md", "# t\n\n## Tasks\n\n- [ ] 1. Reuse what CLUB DELETION does\n")
        self.write("changes/purge/hive-plan.log.md", "club deletion, club restoration\n")
        self.change("unrelated")

    def test_searches_for_what_the_deltas_name(self):
        self.project()
        out = self.fits("related", "first")
        for expected in ("specification " + CAP, "ID SPEC-000000000001", "requirement 'Club deletion'", "requirement 'Club restoration'",
                         "scenario 'Owner restores an archived club'", "scenario 'Owner tries to delete'", "ID REQ-000000000101", "ID REQ-000000000002",
                         "ID SCN-000000000101", "ID SCN-000000000005", "ID DELTA-000000000001"):
            self.assertIn("  %s\n" % expected, out.split("NAMED IN")[0])
        self.assertNotIn("Club archiving", out.split("NAMED IN")[0])     # not touched by the delta

    def test_new_names_of_what_is_renamed_are_searched_for(self):
        self.living()
        self.change("c", "## RENAMED Requirements\n\n### Requirement: Club deletion\n**After:** Club removal\n\n## MODIFIED Requirements\n\n"
                    "### Requirement: Club deletion\n\n#### RENAMED Scenario: Owner deletes a club\n**After:** Owner removes a club\n")
        for text in (None, self.run_tool("assign", "c")):       # as a draft and completed
            out = self.run_tool("related", "c")[1]
            for expected in ("requirement 'Club deletion'", "requirement 'Club removal'", "scenario 'Owner deletes a club'", "scenario 'Owner removes a club'"):
                self.assertIn(expected, out)

    def test_lists_declared_structural_and_named_relations(self):
        self.project()
        out = self.run_tool("related", "first")[1]
        named, rest = out.split("NAMED IN", 1)[1].split("NOT NAMED IN")
        self.assertIn("second\n  depends on first", named)
        self.assertIn("specs/%s: a delta for the same specification; both change requirement 'Club restoration'" % CAP, named)
        self.assertIn("purge\n  tasks.md:5  requirement 'Club deletion'  | - [ ] 1. Reuse what CLUB DELETION does", named)
        self.assertNotIn("log.md", out)
        self.assertEqual(rest.split("\n")[1].strip(), "unrelated")
        self.assertIn("places to read, not effects", out)
        self.assertIn("A match is text that was found, also inside a Before", out)

    def test_the_line_that_declares_a_dependency_is_shown_in_the_same_specification(self):
        """Closing removes it, so it has to be found, also where both changes have a delta for the specification."""
        self.living()
        self.change("first", HEAD + modified(restate()))
        self.change("second", HEAD + modified(op("#### ADDED Scenario: Later", 2, creates=ident("SCN", 5), depends=ident("DELTA", 1), body=STEPS)
                                              .join(("### Requirement: Club deletion [%s]\n\n" % REQ2, ""))))
        named = self.run_tool("related", "first")[1].split("NAMED IN", 1)[1]
        self.assertIn("second\n  depends on first\n", named)
        self.assertRegex(named, r"specs/%s:\d+  ID DELTA-000000000001  \| \*\*Depends on:\*\* DELTA-000000000001" % CAP)

    def test_id_of_an_operation_that_is_only_named_is_a_match_and_no_dependency(self):
        """The line is listed in the same specification, and only a declaration makes it `depends on`."""
        self.living()
        self.change("first", HEAD + modified(restate()))
        self.change("second", HEAD + modified("### Requirement: Club deletion [%s]\n\n" % REQ2,
                                              op("#### ADDED Scenario: Later", 2, creates=ident("SCN", 5), body=STEPS + "- **AND** see DELTA-000000000001")))
        named = self.fits("related", "first").split("NAMED IN", 1)[1]
        self.assertRegex(named, r"specs/%s:\d+  ID DELTA-000000000001  \| - \*\*AND\*\* see DELTA-000000000001" % CAP)
        self.assertNotIn("depends on first", named)
        self.assertNotRegex(named, r"specs/%s:\d+  (requirement|scenario|ID (REQ|SPEC|SCN))" % CAP)

    def test_prerequisite_is_listed(self):
        self.project()
        self.assertIn("first\n  is a prerequisite of second", self.run_tool("related", "second")[1])
        self.change("second", ProjectedState.OPERATION)
        self.assertIn("first\n  is a prerequisite of second", self.run_tool("related", "second")[1])
        self.assertIn("second\n  depends on first", self.run_tool("related", "first")[1])

    def test_id_is_found_in_other_files_and_inside_a_before(self):
        self.project()
        self.write("changes/unrelated/design.md", "# d\n\nSee REQ-000000000002.\n")
        self.change("quoting", "# Other [SPEC-000000000009]\n\n" + modified(op("### Requirement: Rule", 9, ident("REQ", 9), before="As [REQ-000000000002] says.", after="It SHALL x.")),
                    cap=OTHER)
        out = self.run_tool("related", "first")[1]
        self.assertIn("unrelated\n  design.md:3  ID REQ-000000000002  | See REQ-000000000002.", out)
        self.assertRegex(out, r"quoting\n  specs/other\.md:\d+  ID REQ-000000000002  \| > As \[REQ-000000000002\] says\.")

    def test_delta_of_the_same_specification_is_listed_by_line_only_for_a_term(self):
        self.project()
        self.assertNotRegex(self.run_tool("related", "first")[1], r"specs/clubs/lifecycle\.md:\d+  ")
        self.assertRegex(self.run_tool("related", "first", "--term", "member")[1], r"specs/clubs/lifecycle\.md:\d+  term 'member'")

    def test_term_finds_a_change_for_another_specification(self):
        self.project()
        self.write("changes/purge/tasks.md", "# t\n")
        self.assertIn("purge", self.run_tool("related", "first")[1].split("NOT NAMED IN")[1])
        out = self.run_tool("related", "first", "--term", "DELET")[1]
        self.assertRegex(out.split("NOT NAMED IN")[0], r"purge\n  specs/clubs/inactivity\.md:\d+  term 'DELET'  \| - \*\*THEN\*\* the club is deleted")

    def test_search_without_a_change(self):
        self.project()
        named = self.fits("related", "--term", "restor").split("NAMED IN", 1)[1].split("NOT NAMED IN")[0]
        self.assertIn("first\n", named)
        self.assertIn("second\n", named)

    def test_nothing_to_search_for(self):
        self.project()
        self.refuses("related", says="give at least one --term", code=2)
        self.refuses("related", "nope", code=2)
        self.refuses("related", "REQ-1", says="not a well-formed ID", code=2)

    def test_nothing_found_succeeds(self):
        self.living()
        self.change("c", RESTORATION)
        self.assertIn("no other change", self.fits("related", "c"))


class Status(Case):
    """Requirement: Status."""

    def test_reports_what_the_files_say_and_changes_nothing(self):
        self.living()
        self.write("ideas/some-idea/idea.md", "# Idea\n\n## What and why\nx\n\n## Open Questions\n")
        self.change("first", RESTORATION)
        self.write("changes/first/hive-design.log.md", "# log\n")
        self.write("changes/first/tasks.md", """# t

## Tasks

- [x] 1. First
  - Verify: test a
  - Evidence: ran on 2026-12-12, passed
- [x] 2. Second
  - Verify: test b
- [ ] 3. Third
  - Verify: test c
  - Reopened: 2026-12-12, by review
- [ ] 4. Fourth

## Findings

- Reused the existing guard.

## Open Questions

- Which order?
- And when?
""")
        self.change("second", ProjectedState.DEPENDENT, depends=["first"])
        self.write("changes/archive-hang.hive-fix.log.md", "# log\n")
        out = self.fits("status")
        for expected in ("some-idea", "Open Questions is empty", "2 open question(s)", "depends on first", "needed by  second",
                         "also changed by second", "changes/archive-hang.hive-fix.log.md", "design.md  not there"):
            self.assertIn(expected, out)
        blocks = out.split("\nsecond\n")
        self.assertEqual(len(blocks), 2)
        self.assertIn("  tasks.md   2 open question(s); 1 finding(s); 2 of 4 tasks ticked; 1 reopened; "
                      "1 without a Verify line; 1 ticked without an Evidence line\n", blocks[0])
        self.assertTrue(blocks[0].endswith("  logs       hive-design.log.md"))
        self.assertNotIn("tasks.md   2 open", blocks[1])
        data = json.loads(self.run_tool("status", "--json")[1])
        self.assertEqual(data["ideas"], [{"name": "some-idea", "files": {"idea.md": {"open_questions": "empty", "findings": 0}}, "logs": []}])
        self.assertEqual(data["activities_without_folder"], ["archive-hang.hive-fix.log.md"])
        first, second = data["changes"]
        self.assertEqual(first["files"]["tasks.md"], {
            "open_questions": 2, "findings": 1,
            "tasks": {"total": 4, "ticked": 2, "without_verify": ["4. Fourth"],
                      "ticked_without_evidence": ["2. Second"], "reopened": ["3. Third"]}})
        self.assertEqual((first["name"], first["depends_on"], first["needed_by"], first["logs"]), ("first", [], ["second"], ["hive-design.log.md"]))
        self.assertEqual((second["name"], second["depends_on"], second["needed_by"], second["logs"]), ("second", ["first"], [], []))
        self.assertEqual(second["files"], {"idea.md": {"open_questions": "none", "findings": 0}})
        self.assertEqual(second["deltas"], {CAP: {"problems": [], "notes": [], "also_changed_by": ["first"], "same_elements": {}}})

    def test_derived_dependency(self):
        self.living()
        self.change("first", RESTORATION)
        self.change("second", ProjectedState.OPERATION)
        out = self.fits("status")
        first, second = out.split("\nsecond\n")
        self.assertIn("  needed by  second", first)
        self.assertIn("  depends on first\n", second)
        data = json.loads(self.run_tool("status", "--json")[1])["changes"]
        self.assertEqual([(c["depends_on"], c["needed_by"]) for c in data], [([], ["second"]), (["first"], [])])

    def test_same_scenario_under_different_names(self):
        steps = "- **WHEN** an owner of the club deletes it\n- **THEN** the club and its data are removed"
        self.living()
        for name, called in (("first", "Owner deletes a club"), ("second", "An older name")):
            self.change(name, HEAD + modified(DELETION, op("#### MODIFIED Scenario: " + called, 1 if name == "first" else 2, SCN2, before=steps, after=STEPS)))
        self.assertIn("second alters the same: scenario 'Owner deletes a club' [SCN-000000000002]", self.fits("status", "first"))

    def test_while_a_specification_lacks_ids(self):
        self.living(other=without_ids(OTHER_SPEC))
        self.change("c", RESTORATION)
        for command in (("status",), ("status", "c")):
            out = self.fits(*command)
            self.assertIn("specs/%s: waits: specifications in specs/ lack IDs" % CAP, out)
            self.assertNotIn("fits", out.replace("Whether a delta fits is not said", ""))
            self.assertIn("specs/other.md: 3 without an ID", out)

    def assertOnlyChange(self, out, name):
        """Scenario `One change`: only that change is reported, in full, and nothing of the overview."""
        data = json.loads(out)
        self.assertEqual(list(data), ["changes"], "the overview's other parts are not reported")
        self.assertEqual([c["name"] for c in data["changes"]], [name])
        return data["changes"][0]

    def two_changes(self):
        self.living()
        self.write("ideas/some-idea/idea.md", "# Idea\n\n## What and why\nx\n\n## Open Questions\n")
        self.change("first", RESTORATION)
        self.change("other", new_spec(200), cap="clubs/other.md")

    def test_one_change_and_json(self):
        self.two_changes()
        change = self.assertOnlyChange(self.fits("status", "first", "--json"), "first")
        self.assertEqual(change["files"], {"idea.md": {"open_questions": "none", "findings": 0}})
        self.assertEqual(change["deltas"], {CAP: {"problems": [], "notes": [], "also_changed_by": [], "same_elements": {}}})
        text = self.fits("status", "first")
        self.assertNotIn("other", text)
        self.assertNotIn("some-idea", text)

    def test_check_of_one_change_rejects_the_overview(self):
        """Negative control: the earlier assertion held for the unfiltered overview too; this one does not."""
        self.two_changes()
        unfiltered = self.run_tool("status", "--json")[1]
        self.assertIn('"open_questions": "none"', unfiltered)   # what the test checked before
        with self.assertRaises(AssertionError):
            self.assertOnlyChange(unfiltered, "first")
        with self.assertRaises(AssertionError):
            self.assertOnlyChange(json.dumps({"changes": json.loads(unfiltered)["changes"]}), "first")


UNIT = ".old.hive-migrate"
PARTS = ("u/a.md", "u/b.md", "u/c.md")


class Staged(Case):
    """A project with a staged migration unit of three specifications."""

    def staged(self, *written, text=None, extra=""):
        self.living()
        for n, cap in enumerate(PARTS):
            number = 600 + 10 * n
            body = text if text and n == 0 else "The system SHALL do %d." % n
            self.write("changes/%s/specs/%s" % (UNIT, cap), new_spec(number, "Part %d" % n, body))
            if cap in written:
                self.write("specs/" + cap, new_spec_file(number, "Part %d" % n, body))
        self.write("changes/old.hive-migrate.log.md", "# log\n")

    def part(self, n):
        return new_spec_file(600 + 10 * n, "Part %d" % n, "The system SHALL do %d." % n)


class StagedUnit(Staged):
    """Folder whose name begins with a dot; requirement Staged migration unit."""

    def test_folder_with_a_dot_is_no_change_and_can_be_named(self):
        self.living()
        self.change(".x", RESTORATION)
        self.change("c")
        for command in (("status",), ("validate",), ("related", "--term", "restor")):
            self.assertNotIn(".x", self.fits(*command))
        self.assertIn("fits", self.fits("validate", ".x"))
        self.write("ideas/.y/idea.md", "# y\n")
        self.assertNotIn(".y", self.fits("status"))

    def test_nothing_stands(self):
        self.staged()
        out = self.fits("validate", UNIT)
        for cap in PARTS:
            self.assertIn("specs/%s: is missing" % cap, out)
            self.assertIn("specs/%s: fits" % cap, out)
        self.assertIn("nothing of it stands in specs/", out)
        self.assertNotIn(UNIT, self.fits("status"))
        self.assertNotIn(UNIT, self.fits("validate"))

    def test_nothing_stands_and_a_delta_does_not_fit(self):
        self.staged(text="The system SHALL x [REQ-000000000077].")
        self.refuses("validate", UNIT, says=("nothing of it stands", "leads to nothing"))

    def test_all_of_it_stands(self):
        self.staged(*PARTS)
        out = self.fits("validate", UNIT)
        self.assertIn("only the cleanup is outstanding", out)
        for word in ("already", "does not fit", "taken"):
            self.assertNotIn(word, out)
        self.assertNotIn(UNIT, self.fits("status"))
        self.fits("validate")

    def test_a_part_stands(self):
        self.staged("u/b.md")
        self.change("c", RESTORATION)
        rows = ("specs/u/a.md: is missing", "specs/u/b.md: stands exactly as staged", "specs/u/c.md: is missing", "written in part")
        self.refuses("validate", UNIT, says=rows)
        self.refuses("validate", says=rows + ("changes/%s/" % UNIT,))
        for command in (("status",), ("status", "c")):
            out = self.fits(*command)
            for text in rows + ("changes/%s/" % UNIT,):
                self.assertIn(text, out)
        data = json.loads(self.run_tool("status", "--json")[1])["migration_units_in_part"]
        self.assertEqual(data[0]["specifications"], {"u/a.md": "missing", "u/b.md": "stands", "u/c.md": "missing"})

    def test_differences_nobody_sees(self):
        for change, said in (
                (lambda t: t.replace("\n", "\r\n"), "line endings: specs/ has CRLF where the other has LF, first in line 1"),
                (lambda t: "\ufeff" + t, "only specs/ begins with a byte order mark"),
                (lambda t: t.replace("do 1.", "do 1. "), "line 9 (specs/: line 9)"),
                (lambda t: t + "\n", "ends with 1 line break(s), specs/ with 2")):
            self.staged("u/b.md")
            self.write("specs/u/b.md", change(self.part(1)))
            out = self.refuses("validate", UNIT, says=("specs/u/b.md: stands there and differs", "differs from what is staged: specs/u/b.md; missing: specs/u/a.md, specs/u/c.md"))
            self.assertIn(said.replace(" (specs/: line 9)", ""), out)
        self.write("specs/u/b.md", self.part(1).encode().replace(b"do 1.", b"do \xe9."))
        self.refuses("validate", UNIT, says="a byte that is not UTF-8 (0xE9)")

    def test_changes_that_touch_the_unit_wait(self):
        self.staged("u/b.md")
        for name, delta, cap in (
                ("targets", "# Part 1 [SPEC-000000000610]\n\n" + op("## RENAMED Specification", 1, ident("SPEC", 610), before="Part 1", after="X"), "u/b.md"),
                ("refers", HEAD + modified(restate(2, after="It SHALL x as [REQ-000000000610] says.")), CAP),
                ("refers-to-what-is-missing", HEAD + modified(restate(3, after="It SHALL x as [REQ-000000000600] says.")), CAP),
                ("takes-the-place", new_spec(700), "u/c.md")):
            with self.subTest(name):
                self.change("c", delta, cap=cap)
                self.change("next", RESTORATION, depends=["c"])
                out = self.refuses("validate", "c", says="the migration unit staged in changes/%s/ stands in specs/ only in part" % UNIT)
                self.assertEqual(len(re.findall(r"^  - ", out, re.M)), 1, out)
                self.refuses("validate", "next", says="no projected state")
                shutil.rmtree(os.path.join(self.root, "changes", "c"))
        self.change("free", HEAD + modified(restate(9)))
        self.fits("validate", "free")

    def test_unit_that_does_not_stand_in_part_holds_up_nothing(self):
        for written in ((), PARTS):
            self.staged(*written)
            self.change("c", new_spec(700), cap="u/d.md")
            self.fits()

    def test_staged_operation_is_none_of_a_pending_change(self):
        self.staged()
        self.change("c", HEAD + modified(restate(depends=ident("DELTA", 601))))
        self.refuses("validate", "c", says="'DELTA-000000000601', which no pending change holds")

    def test_directory_that_is_gone(self):
        self.staged("u/b.md")
        shutil.rmtree(os.path.join(self.root, "changes", UNIT))
        self.assertNotIn("migrat", self.fits("status").replace("old.hive-migrate.log.md", ""))
        self.fits("validate")


class FinishingAndWithdrawing(Staged):
    """The scenarios on a staged unit in Consolidation; requirement Withdrawing a migration unit."""

    def specs(self):
        return {p: h for p, h in self.tree().items() if p.startswith("specs/")}

    def rest(self):
        return {p: h for p, h in self.tree().items() if not p.startswith("specs/u/")}

    def test_whole_unit_is_written(self):
        self.staged()
        code, out = self.run_tool("consolidate", UNIT)
        self.assertEqual(code, 0, out)
        for n, cap in enumerate(PARTS):
            self.assertIn("created: specs/" + cap, out)
            self.assertEqual(self.read("specs/" + cap), self.part(n))
        self.fits("validate", UNIT)

    def test_only_what_is_missing_is_written(self):
        self.staged("u/b.md")
        path = os.path.join(self.root, "specs", "u", "b.md")
        os.utime(path, (1000000000, 1000000000))
        before, rest = os.stat(path), self.rest()
        code, out = self.run_tool("consolidate", UNIT)
        self.assertEqual(code, 0, out)
        after = os.stat(path)
        self.assertEqual((after.st_mtime_ns, after.st_ino), (before.st_mtime_ns, before.st_ino))
        self.assertEqual([self.read("specs/" + cap) for cap in PARTS], [self.part(n) for n in range(3)])
        self.assertNotIn("created: specs/u/b.md", out)
        self.assertIn("Untouched, because they stood there exactly as staged: specs/u/b.md", out)
        self.assertEqual(self.rest(), rest)

    def test_unit_that_stands_completely(self):
        self.staged(*PARTS)
        self.assertIn("Nothing remains to be consolidated", self.fits("consolidate", UNIT))

    def test_specification_that_differs(self):
        self.staged("u/b.md")
        self.write("specs/u/b.md", self.part(1).replace("do 1.", "do 1. "))
        for command in ("consolidate", "withdraw"):
            self.refuses(command, UNIT, says=("specs/u/b.md", "differs", "Nothing was changed"))

    def test_reference_of_what_stands_to_something_that_was_removed_since(self):
        self.staged("u/a.md", text="The system SHALL x as [REQ-000000000009] says.")
        self.write("specs/" + OTHER, OTHER_SPEC.replace("REQ-000000000009", "REQ-000000000019"))
        self.refuses("consolidate", UNIT, says=("specs/u/a.md", "requirement 'Part 0 rule'", "'REQ-000000000009' leads to nothing"))

    def test_reference_of_what_stands_to_what_is_missing(self):
        self.staged("u/a.md", text="The system SHALL x as [REQ-000000000620] says.")
        self.assertEqual(self.run_tool("consolidate", UNIT)[0], 0)
        self.fits("validate")

    def test_reference_to_nothing_outside_the_unit(self):
        self.staged("u/a.md")
        self.write("specs/" + OTHER, OTHER_SPEC.replace("do x.", "do x [REQ-000000000077]."))
        self.assertEqual(self.run_tool("consolidate", UNIT)[0], 0)
        self.refuses("validate", says="leads to nothing")

    def failing(self, function, call):
        real, calls = getattr(os, function), []

        def fail(*args):
            calls.append(args)
            if len(calls) == call:
                raise OSError("not permitted")
            return real(*args)
        setattr(os, function, fail)
        self.addCleanup(setattr, os, function, real)

    def test_second_write_that_fails(self):
        self.staged("u/b.md")
        before = self.tree()
        self.failing("replace", 2)
        self.assertEqual(self.run_tool("consolidate", UNIT)[0], 1)
        self.assertEqual(self.tree(), before)

    def test_withdrawing_what_was_written(self):
        self.staged("u/b.md")
        rest = self.rest()
        code, out = self.run_tool("withdraw", UNIT)
        self.assertEqual(code, 0, out)
        self.assertIn("removed: specs/u/b.md", out)
        self.assertEqual(self.tree(), rest)
        self.assertFalse(self.exists("specs/u"))
        self.assertTrue(self.exists("specs/clubs"))
        self.refuses("withdraw", UNIT, says="nothing of it stands")

    def test_folder_that_holds_something_else_stays(self):
        self.staged("u/b.md")
        self.write("specs/u/mine.md", OTHER_SPEC.replace("000000000009", "000000000008"))
        self.assertEqual(self.run_tool("withdraw", UNIT)[0], 0)
        self.assertEqual(os.listdir(os.path.join(self.root, "specs", "u")), ["mine.md"])

    def test_withdrawing_is_refused(self):
        self.staged(*PARTS)
        self.refuses("withdraw", UNIT, says="is not taken back")
        self.staged("u/b.md")
        for cap in ("u/a.md", "u/c.md"):
            os.remove(os.path.join(self.root, "specs", cap))
        self.change("c", RESTORATION)
        self.refuses("withdraw", "c", says="not the staging directory")
        self.change(".x", RESTORATION)
        self.refuses("withdraw", ".x", says="not the staging directory")
        self.write("changes/%s/specs/u/c.md" % UNIT, "# Part\n\n## Purpose\nx\n\n" + Assigning.ADDS % "R")
        self.refuses("withdraw", UNIT, says="the delta is not completed")
        self.write("changes/%s/specs/u/c.md" % UNIT, HEAD + modified(restate()))
        self.refuses("withdraw", UNIT, says="does not introduce a specification")

    def test_removing_that_fails_midway(self):
        self.staged("u/a.md", "u/b.md")
        before = self.tree()
        self.failing("remove", 2)
        code, out = self.run_tool("withdraw", UNIT)
        self.assertEqual(code, 1)
        self.assertIn("put back", out)
        self.assertEqual(self.tree(), before)


@unittest.skipUnless(hasattr(signal, "SIGKILL"), "no SIGKILL on this platform: a killed process is NOT checked")
class KilledProcess(Staged):
    """Writing that cannot be put back: a process that is killed while it consolidates a staged unit (D146)."""

    # Runs the script as it is. The wrapping of os.replace is code of this test: after the first file it waits.
    CHILD = """
import importlib.util, os, sys, time
script, root, unit, marker = sys.argv[1:]
spec = importlib.util.spec_from_file_location("hive", script)
hive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hive)
real = os.replace
def replace_and_wait(a, b):
    real(a, b)
    open(marker, "w").close()
    time.sleep(60)
os.replace = replace_and_wait
hive.main(["--root", root, "consolidate", unit])
"""

    def run_fresh(self, root, *argv):
        done = subprocess.run([sys.executable, SCRIPT, "--root", root] + list(argv), capture_output=True, text=True)
        return done.returncode, done.stdout + done.stderr

    def killed(self, child, wait=20):
        """Starts the child, kills it once the marker is there, and says whether the marker came."""
        with tempfile.TemporaryDirectory() as outside:
            marker = os.path.join(outside, "first-file-is-in-place")
            process = subprocess.Popen([sys.executable, "-c", child, SCRIPT, self.root, UNIT, marker],
                                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try:
                end = time.monotonic() + wait
                while not os.path.exists(marker) and process.poll() is None and time.monotonic() < end:
                    time.sleep(0.01)
                there = os.path.exists(marker)
            finally:
                process.kill()
                process.wait()
        self.assertEqual(process.returncode == -signal.SIGKILL, there)
        return there

    def test_what_is_found_afterwards(self):
        self.staged()
        self.change("touches", HEAD + modified(restate(2, after="It SHALL x as [REQ-000000000600] says.")))
        self.change("free", HEAD + modified(restate(3)))
        staged = {p: h for p, h in self.tree().items() if UNIT in p}
        self.assertTrue(self.killed(self.CHILD), "the marker never came: the process was not killed where the test says")

        def unchanged(root):
            self.assertEqual({p: h for p, h in self.tree().items() if UNIT in p} if root == self.root else staged, staged)
        there = [cap for cap in PARTS if self.exists("specs/" + cap)]
        self.assertEqual(there, ["u/a.md"])
        self.assertEqual(self.read("specs/u/a.md"), self.part(0))
        left = [n for n in os.listdir(os.path.join(self.root, "specs", "u")) if n.endswith(".tmp")]
        self.assertEqual(len(left), 2, "temporary files stay after a killed process")

        rows = ("specs/u/a.md: stands exactly as staged", "specs/u/b.md: is missing", "specs/u/c.md: is missing", "written in part")
        for code, command in ((1, ("validate", UNIT)), (0, ("status",)), (1, ("validate",))):
            status, out = self.run_fresh(self.root, *command)
            self.assertEqual(status, code, out)
            for text in rows + ((UNIT,) if command[-1] != UNIT else ()):
                self.assertIn(text, out)
            self.assertNotIn(".tmp", out)
        status, out = self.run_fresh(self.root, "validate", "touches")
        self.assertEqual(status, 1)
        self.assertIn(UNIT, out)
        self.assertEqual(self.run_fresh(self.root, "validate", "free")[0], 0)
        unchanged(self.root)

        with tempfile.TemporaryDirectory() as second:
            copy_ = os.path.join(second, "project")
            shutil.copytree(self.root, copy_)
            status, out = self.run_fresh(copy_, "withdraw", UNIT)
            self.assertEqual(status, 0, out)
            self.assertFalse(any(os.path.exists(os.path.join(copy_, "specs", cap)) for cap in PARTS))
            for cap in PARTS:
                with open(os.path.join(copy_, "changes", UNIT, "specs", cap), "rb") as f:
                    self.assertEqual(hashlib.sha256(f.read()).hexdigest(), staged["changes/%s/specs/%s" % (UNIT, cap)])
        status, out = self.run_fresh(self.root, "consolidate", UNIT)
        self.assertEqual(status, 0, out)
        self.assertEqual([self.read("specs/" + cap) for cap in PARTS], [self.part(n) for n in range(3)])
        unchanged(self.root)

    def test_without_the_wrapping_the_marker_never_comes(self):
        """Shows that the kill falls where the test above says: the marker is made by the wrapping alone."""
        self.staged()
        self.assertFalse(self.killed(self.CHILD.replace("os.replace = replace_and_wait", "")))

    def test_nothing_was_added_to_the_script_for_this(self):
        with open(SCRIPT, encoding="utf-8") as f:
            text = f.read()
        for name in ("replace_and_wait", "marker", "environ", "getenv"):
            self.assertNotIn(name, text)


if __name__ == "__main__":
    unittest.main()
