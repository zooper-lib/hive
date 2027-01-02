"""Tests of plugin/scripts/hive.py. Run: python3 -m unittest discover tests/tooling

Each class names the requirement of specs/product/tooling/specification-tooling.md it shows.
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
from unittest.mock import patch

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "..", "plugin", "scripts", "hive.py")
FORMAT = os.path.join(HERE, "..", "..", "plugin", "docs", "specification-format.md")
spec = importlib.util.spec_from_file_location("hive", SCRIPT)
hive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hive)

CAP = "product/clubs/lifecycle.md"
OTHER = "product/other.md"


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
            self.write("changes/c/specs/product/new/%s.md" % name, new_spec(200 + 10 * n, "New " + name))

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
        self.assertFalse(self.exists("specs/product/new"))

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
        self.fail_at(1, lambda: seen.extend(n for n in os.listdir(os.path.join(self.root, "specs", "product", "new"))))
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
        self.assertEqual(len([n for n in seen if n.startswith(".hive-") and n.endswith(".tmp")]), 3)
        self.assertEqual(sorted(os.listdir(os.path.join(self.root, "specs", "product", "new"))), ["a.md", "b.md", "c.md"])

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
        self.write("changes/.x.hive-migrate/specs/product/a.md", "### Requirement: A [REQ-222222222222]\n")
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
        self.change("c", new_spec(200), cap="product/billing/fees.md")
        self.fits()
        self.assertEqual(self.projection("c", "product/billing/fees.md"), new_spec_file(200))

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
        os.rename(os.path.join(self.root, "specs", CAP), os.path.join(self.root, "specs", "product", "moved.md"))
        out = self.fits()
        self.assertIn("note: the specification stands at specs/product/moved.md now", out)
        self.assertIn("specs/product/moved.md", self.run_tool("project", "c")[1].split("\n")[0])
        code, out = self.run_tool("consolidate", "c")
        self.assertEqual(code, 0)
        self.assertIn("specs/product/moved.md", out)
        self.assertIn("delete an archived club", self.read("specs/product/moved.md"))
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
        for command in ("validate", "project", "overview", "consolidate", "status", "related", "assign", "withdraw"):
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
                    out = self.refuses(command, "c", says=("earlier format", mark, "in line %d" % line, "Hive's `specify` skill defines the change again"))
                    self.assertNotIn("upgrade", out)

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
            out = self.refuses(command, "c", says=("specs/product/other.md: 1 without an ID", "Hive's `upgrade` skill converts them"))
            self.assertNotIn("assign --living", out)
            self.assertNotIn(CAP, out)
        for command in (("assign", "d"), ("assign", "c", "--renew", ident("DELTA", 101))):
            self.refuses(*command, says="specs/product/other.md: 1 without an ID")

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
        self.rejects(delta, "more than one element", "scenario 'Owner deletes a club' [SCN-000000000002] in specs/product/clubs/lifecycle.md",
                     "scenario 'Case' [SCN-000000000002] in specs/product/other.md", other=twice)
        self.rejects(RESTORATION.replace("SCN-000000000101", "SCN-000000000009"), "already established", "'Case' [SCN-000000000009] in specs/product/other.md")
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

    def test_added_requirement_needs_a_statement_and_no_scenario(self):
        """The missing statement is the one problem: that no scenario is there is none."""
        out = self.rejects(HEAD + "## ADDED Requirements\n\n" + op("### Requirement: Thin", 1, creates=ident("REQ", 5), body="Something happens."),
                           "ADDED requirement 'Thin'", "has no normative statement with SHALL or MUST", count=1)
        self.assertNotIn("scenario", out)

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
        self.write("changes/c/specs/product/copy.md", HEAD + modified(restate(2)))
        self.refuses("validate", "c", says="alter the same content: the statement of")

    def test_place_that_is_taken(self):
        self.rejects(new_spec(200), "a specification stands at specs/product/clubs/lifecycle.md already: 'Club lifecycle' [SPEC-000000000001]")

    def test_new_specification_takes_only_additions(self):
        self.rejects(new_spec(200) + "\n" + modified(restate()), "only '## ADDED Requirements' is possible", cap="product/new.md")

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


class RequirementWithoutAScenario(Case):
    """Scenario `Requirement without a scenario` of Validation of a delta and of Checking the whole collection, and the
    last line of `Position of what is added`: a valid state, which no output mentions."""

    PLAIN = "The system SHALL store customer data only in the EU."
    LISTED = PLAIN + "\n\n**References:**\n- Rule [REQ-000000000009]\n\n**Rationale:** The contracts say so."
    HEADING = "### Requirement: Place of the data [REQ-000000000003]\n"
    REQ3 = ident("REQ", 3)

    def without(self, text=PLAIN):
        """The living specification with a third requirement that has no scenario."""
        return LIVING + "\n" + self.HEADING + text + "\n"

    def silent(self, out):
        self.assertNotRegex(out, r"(?i)\b(no|without|lacks?|missing|needs?)\b[^\n]*\bscenarios?\b")

    def gives(self, delta, expected, living=LIVING):
        super().gives(delta, expected, living)
        self.silent(self.fits())
        self.silent(self.fits("validate"))
        self.silent(self.run_tool("status", "c")[1])

    def test_added_by_a_draft(self):
        self.living()
        self.change("c", "## ADDED Requirements\n\n### Requirement: Place of the data\n" + self.PLAIN + "\n")
        code, out = self.run_tool("assign", "c")
        self.assertEqual(code, 0, out)
        self.assertIn("completed: changes/c/specs/" + CAP, out)
        self.silent(out)
        self.silent(self.fits())
        self.assertEqual(without_ids(self.projection()), without_ids(self.without()))
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
        shutil.rmtree(os.path.join(self.root, "changes"))
        self.silent(self.fits("validate"))

    def test_added_with_a_list_and_a_rationale(self):
        self.gives(HEAD + "## ADDED Requirements\n\n" + op("### Requirement: Place of the data", 1, creates=self.REQ3, body=self.LISTED),
                   self.without(self.LISTED))

    def test_added_in_a_new_specification(self):
        self.living()
        self.change("c", "# Data\n\n## Purpose\nWhere data are kept.\n\n## ADDED Requirements\n\n### Requirement: Place of the data\n"
                    + self.PLAIN + "\n", cap="product/data.md")
        code, out = self.run_tool("assign", "c")
        self.assertEqual(code, 0, out)
        self.silent(out)
        self.assertEqual(without_ids(self.projection("c", "product/data.md")),
                         "# Data\n\n## Purpose\nWhere data are kept.\n\n## Requirements\n\n### Requirement: Place of the data\n" + self.PLAIN + "\n")

    def test_last_scenario_removed(self):
        steps = "- **WHEN** an owner of the club deletes it\n- **THEN** the club and its data are removed"
        self.gives(HEAD + modified(DELETION, op("#### REMOVED Scenario: Owner deletes a club", 1, SCN2, before=steps, reason="It only repeats.")),
                   LIVING.split("\n#### Scenario: Owner deletes a club")[0])

    def test_last_scenario_removed_by_a_draft(self):
        self.living()
        self.change("c", "## MODIFIED Requirements\n\n### Requirement: Club deletion\n\n#### REMOVED Scenario: Owner deletes a club\n**Reason:** x\n")
        code, out = self.run_tool("assign", "c")
        self.assertEqual(code, 0, out)
        self.silent(out)
        self.fits()

    def test_statement_modified(self):
        after = "The system SHALL store customer data only in Germany."
        self.gives(HEAD + modified(op("### Requirement: Place of the data", 1, self.REQ3, before=self.PLAIN, after=after)),
                   self.without(after), self.without())

    def test_renamed(self):
        self.gives(HEAD + "## RENAMED Requirements\n\n" + op("### Requirement: Place of the data", 1, self.REQ3, before="Place of the data", after="Data in the EU"),
                   self.without().replace("Requirement: Place of the data", "Requirement: Data in the EU"), self.without())

    def test_rationale_added_modified_and_removed(self):
        def rationale(verb, **more):
            return HEAD + modified(self.HEADING + "\n", op("#### %s Rationale" % verb, 1, self.REQ3, **more))
        old, new = "\n\n**Rationale:** Old.", "\n\n**Rationale:** New."
        for delta, expected, living in (
                (rationale("ADDED", after="New."), self.PLAIN + new, self.PLAIN),
                (rationale("MODIFIED", before="Old.", after="New."), self.PLAIN + new, self.PLAIN + old),
                (rationale("REMOVED", before="Old.", reason="gone"), self.PLAIN, self.PLAIN + old)):
            with self.subTest(expected=expected, living=living):
                self.gives(delta, self.without(expected), self.without(living))

    def test_requirement_removed(self):
        self.gives(HEAD + "## REMOVED Requirements\n\n" + op("### Requirement: Place of the data", 1, self.REQ3, before=self.LISTED, reason="gone"),
                   LIVING, self.without(self.LISTED))

    def test_scenarios_added_follow_the_statement_the_list_and_the_rationale(self):
        added = [op("#### ADDED Scenario: " + name, n, creates=ident("SCN", 120 + n), body=STEPS) for n, name in ((1, "Second"), (2, "First"))]
        after = "".join("\n\n#### Scenario: %s [%s]\n%s" % (name, ident("SCN", 120 + n), STEPS.rstrip("\n")) for n, name in ((1, "Second"), (2, "First")))
        for text in (self.LISTED, self.PLAIN):
            self.gives(HEAD + modified(self.HEADING + "\n", *added), self.without(text + after), self.without(text))

    def test_whole_collection(self):
        """It is no fault, and it holds up no change: neither one beside it nor one in its own specification."""
        self.living(self.without(self.LISTED))
        self.silent(self.fits("validate"))
        self.change("a", RESTORATION)
        self.change("b", new_spec(200), cap="product/billing/fees.md")
        out = self.fits("validate")
        self.assertIn("No fault found in 2 specification(s) and 2 pending change(s)", out)
        self.silent(out)
        for name in "ab":
            self.silent(self.fits("validate", name))


class Kinds(Case):
    """The kind of intent a path says. Requirements: Validation of a delta (Delta outside both collections, Specification
    that was moved, Delta and target in different collections, Target outside both collections), Running a command (What
    identifies things) and Checking the whole collection (Specification without a kind). Each test has a tree that fits
    and one that does not."""

    CHANGED = HEAD + modified(restate())
    NO_KIND = ("clubs/lifecycle.md", "lifecycle.md", "x/product/y.md", "x/technical/y.md", "product.md", "products/y.md")

    def at(self, cap, text=LIVING):
        """The only living specification, at this path below specs/."""
        shutil.rmtree(os.path.join(self.root, "specs"), True)
        self.write("specs/" + cap, text)

    def delta(self, cap, text):
        """The only delta of the change, at this path below its specs/."""
        shutil.rmtree(os.path.join(self.root, "changes"), True)
        self.change("c", text, cap=cap)

    def problems(self, out):
        return len(re.findall(r"^  - ", out, re.M))

    def test_new_specification_outside_both_collections(self):
        self.living()
        for cap in ("product/fees.md", "technical/fees.md", "product/x/technical/y.md", "technical/product/y.md"):
            with self.subTest(cap):
                self.delta(cap, new_spec(200))
                self.fits()
        for cap in self.NO_KIND:
            with self.subTest(cap):
                self.delta(cap, new_spec(200))
                out = self.refuses("validate", "c", says=("changes/c/specs/%s" % cap, "outside specs/product/ and specs/technical/",
                                                          "Nothing is moved"))
                self.assertEqual(self.problems(out), 1, out)
                self.refuses("consolidate", "c", says="Not consolidated")

    def test_delta_for_an_existing_specification_outside_both_collections(self):
        self.living()
        self.delta(CAP, self.CHANGED)
        self.fits()
        for cap in self.NO_KIND:
            with self.subTest(cap):
                self.delta(cap, self.CHANGED)
                out = self.refuses("validate", "c", says=("changes/c/specs/%s" % cap, "outside specs/product/ and specs/technical/"))
                self.assertEqual(self.problems(out), 1, out)

    def test_target_outside_both_collections(self):
        for cap in self.NO_KIND:
            with self.subTest(cap):
                self.at(cap)
                self.delta(CAP, self.CHANGED)
                out = self.refuses("validate", "c", says=("its specification stands at specs/%s" % cap, "without a kind",
                                                          "Nothing is moved"))
                self.assertEqual(self.problems(out), 1, out)
                self.refuses("consolidate", "c", says="Not consolidated")

    def test_delta_and_target_in_different_collections(self):
        product, technical = "product/clubs/lifecycle.md", "technical/clubs/lifecycle.md"
        for living, delta in ((product, technical), (technical, product), ("technical/x/product/y.md", "product/x/technical/y.md")):
            with self.subTest(living):
                self.at(living)
                self.delta(living, self.CHANGED)
                self.fits()
                self.delta(delta, self.CHANGED)
                out = self.refuses("validate", "c", says=(
                    "changes/c/specs/%s says %s intent" % (delta, delta.split("/")[0]),
                    "specs/%s says %s intent" % (living, living.split("/")[0]), "nothing is moved"))
                self.assertEqual(self.problems(out), 1, out)
                self.refuses("consolidate", "c", says="Not consolidated")

    def test_specification_moved_within_its_collection(self):
        for living, delta in (("technical/a/b.md", "technical/c.md"), ("product/x/technical/y.md", "product/y.md")):
            with self.subTest(living):
                self.at(living)
                self.delta(delta, self.CHANGED)
                self.assertIn("note: the specification stands at specs/%s now" % living, self.fits())
        self.delta("technical/y.md", self.CHANGED)
        self.assertNotIn("note:", self.refuses("validate", "c"))

    def test_the_whole_collection_reports_a_specification_without_a_kind(self):
        self.living()
        self.change("c", RESTORATION)
        self.fits("validate")
        for cap in self.NO_KIND:
            with self.subTest(cap):
                self.living()
                self.write("specs/" + cap, OTHER_SPEC.replace("000000000009", "000000000008"))
                out = self.refuses("validate", says=("specs/%s: " % cap, "without a kind", "Nothing is moved", "1 fault(s) in 1 place(s)"))
                self.assertNotIn("changes/c", out)
                self.fits("validate", "c")          # it holds up no change that does not concern it
                self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
                self.assertEqual(self.read("specs/" + CAP), RESTORED)
                os.remove(os.path.join(self.root, "specs", cap))

    def test_one_delta_in_a_wrong_place_keeps_the_whole_change_from_being_consolidated(self):
        self.living()
        self.change("c", RESTORATION)
        self.write("changes/c/specs/fees.md", new_spec(200))
        out = self.refuses("consolidate", "c", says=("Not consolidated", "changes/c/specs/fees.md"))
        self.assertFalse(self.exists("specs/fees.md"), out)
        self.write("changes/c/specs/product/fees.md", new_spec(200))
        os.remove(os.path.join(self.root, "changes/c/specs/fees.md"))
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)

    def test_the_first_technical_specification_creates_its_collection(self):
        self.living()
        self.assertFalse(self.exists("specs/technical"))
        self.change("c", new_spec(200), cap="technical/storage/notes.md")
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
        self.assertEqual(self.read("specs/technical/storage/notes.md"), new_spec_file(200))
        shutil.rmtree(os.path.join(self.root, "changes"))
        self.fits("validate")

    def test_a_draft_outside_both_collections_is_completed_and_reported(self):
        self.living()
        draft = "# Fees\n\n## Purpose\nWhat it costs.\n\n" + Assigning.ADDS % "Fee"
        self.delta("fees.md", draft)
        before = self.tree()
        status, out = self.run_tool("assign", "c")
        self.assertEqual(status, 1, out)
        for text in ("completed: changes/c/specs/fees.md", "are complete and do not fit yet", "outside specs/product/ and specs/technical/"):
            self.assertIn(text, out)
        self.assertEqual({p for p, h in self.tree().items() if before.get(p) != h}, {"changes/c/specs/fees.md"})
        self.assertRegex(self.read("changes/c/specs/fees.md"), r"\*\*Creates:\*\* SPEC-\w{12}")
        self.delta("product/fees.md", draft)
        self.assertEqual(self.run_tool("assign", "c")[0], 0)

    def test_a_draft_at_the_path_of_the_earlier_layout_is_not_completed(self):
        self.living()
        self.delta("clubs/lifecycle.md", DRAFT)
        self.refuses("assign", "c", says=("no file was changed", "there is no specification at specs/clubs/lifecycle.md"))
        self.delta(CAP, DRAFT)
        self.assertEqual(self.run_tool("assign", "c")[0], 0)


class ReferencesAcrossTheKinds(Case):
    """Reference from a product specification to a technical one, of the requirements Validation of a delta and Checking
    the whole collection. `Other` is a technical specification here, and `Club lifecycle` a product specification."""

    TECHNICAL = "technical/other.md"
    ELEMENTS = (ident("SPEC", 9), ident("REQ", 9), ident("SCN", 9))

    def setUp(self):
        super().setUp()
        self.living(other=None)
        self.write("specs/" + self.TECHNICAL, OTHER_SPEC)

    def refused(self, delta, *says, cap=CAP, count=1):
        self.change("c", delta, cap=cap)
        out = self.refuses("validate", "c", says=("a product specification does not refer to a technical one",) + says)
        self.assertEqual(len(re.findall(r"^  - ", out, re.M)), count, out)
        self.refuses("consolidate", "c", says="Not consolidated")

    def test_what_a_product_delta_adds_or_rewrites(self):
        steps = "- **WHEN** x\n- **THEN** y as [%s] says\n"
        for element in self.ELEMENTS:
            for delta, n in ((modified(restate(after="It SHALL x as [%s] says." % element)), 1),
                             (modified(restate(after="It SHALL x.\n\n**References:**\n- Rule [%s]" % element)), 1),
                             (modified(op("#### MODIFIED Rationale", 2, REQ2, before="A club belongs to the people who run it.",
                                          after="As [%s] has it." % element)), 2),
                             (modified(op("#### ADDED Scenario: More", 3, creates=ident("SCN", 103), body=steps % element)), 3)):
                if "ADDED" in delta or "Rationale" in delta:
                    delta = delta.replace("## MODIFIED Requirements\n\n", "## MODIFIED Requirements\n\n### Requirement: Club deletion [%s]\n\n" % REQ2)
                with self.subTest(element, n=n):
                    self.refused(HEAD + delta, "[%s]" % ident("DELTA", n), "[%s] in specs/technical/other.md" % element)
        shutil.rmtree(os.path.join(self.root, "changes"))
        self.refused(new_spec(200, text="The system SHALL x as [%s] says." % ident("REQ", 9)), cap="product/fees.md")

    def test_technical_element_the_same_change_introduces(self):
        self.write("changes/c/specs/technical/storage.md", new_spec(200, "Storage"))
        self.change("c", HEAD + modified(restate(after="It SHALL x as [%s] says." % ident("REQ", 200))))
        out = self.refuses("validate", "c", says=("[%s]" % ident("DELTA", 1), "[%s] in specs/technical/storage.md" % ident("REQ", 200)))
        self.assertIn("specs/technical/storage.md: fits", out)

    def test_from_technical_to_product_and_within_a_kind(self):
        self.write("specs/product/third.md", OTHER_SPEC.replace("000000000009", "000000000008"))
        for cap, element in (("technical/storage.md", REQ1), ("technical/storage.md", ident("REQ", 9)), ("product/fees.md", REQ1),
                             ("product/fees.md", ident("REQ", 8))):
            with self.subTest(cap, element=element):
                shutil.rmtree(os.path.join(self.root, "changes"), True)
                self.change("c", new_spec(200, text="The system SHALL x as [%s] says." % element), cap=cap)
                self.fits()
        self.change("c", "# Other [%s]\n\n" % ident("SPEC", 9) + modified(op(
            "### Requirement: Rule", 1, ident("REQ", 9), before="The system SHALL do x.", after="It SHALL x as [%s] says." % REQ1)),
            cap=self.TECHNICAL)
        self.write("changes/c/specs/product/fees.md", new_spec(200))
        self.fits()

    def test_reason_of_a_removal(self):
        removal = HEAD + "## REMOVED Requirements\n\n" + op(
            "### Requirement: Club deletion", 1, REQ2, before=LIVING.split(DELETION.strip() + "\n")[1], reason="[%s] takes its place.")
        self.change("c", removal % ident("REQ", 9))
        self.fits()
        self.change("c", removal % ident("REQ", 77))
        self.refuses("validate", "c", says="'%s' leads to nothing" % ident("REQ", 77))

    def test_reference_that_stood_there_before(self):
        refers = LIVING.replace("**Rationale:** A club belongs to the people who run it.", "**Rationale:** As [%s] has it." % ident("REQ", 9))
        self.assertNotEqual(refers, LIVING)
        self.living(refers, other=None)
        self.change("c", HEAD + modified(restate()))
        self.fits()
        self.refuses("validate", says=("specs/%s: rationale of requirement 'Club deletion' [%s]" % (CAP, REQ2),
                                       "'Rule' [%s] in specs/technical/other.md" % ident("REQ", 9), "1 fault(s) in 1 place(s)"))

    def test_the_whole_collection(self):
        self.fits("validate")
        self.write("specs/" + self.TECHNICAL, OTHER_SPEC.replace("do x.", "do x as [%s] says." % REQ1))
        self.fits("validate")
        for element in self.ELEMENTS:
            with self.subTest(element):
                self.living(LIVING.replace("How a club is archived", "As [%s] has it, how a club is archived" % element), other=None)
                self.refuses("validate", says=("specs/%s: the Purpose" % CAP, "[%s] in specs/technical/other.md" % element,
                                               "a product specification does not refer to a technical one", "1 fault(s)"))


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

    def shown(self, path, *options):
        """What `project c <path>` prints: the line that says which state it is, and the text."""
        return self.fits("project", "c", path, *options).split("\n", 1)

    def test_not_targeted_and_altered_by_the_prerequisite_only(self):
        self.change("c", new_spec(200), depends=["first"], cap="product/fees.md")
        for path in (CAP, "specs/" + CAP):
            head, text = self.shown(path)
            self.assertEqual(text, RESTORED)
            self.assertNotEqual(text, self.read("specs/" + CAP))
            self.assertIn("specs/%s (with the prerequisites of the change carried out" % CAP, head)
            self.assertNotIn("with the change carried out", head)

    def test_not_targeted_and_created_by_the_prerequisite(self):
        self.write("changes/first/specs/product/fees.md", new_spec(200))
        self.change("c", self.DEPENDENT, depends=["first"])
        self.assertEqual(self.shown("product/fees.md")[1], new_spec_file(200))

    def test_not_targeted_and_altered_by_nothing(self):
        for text in (OTHER_SPEC, OTHER_SPEC.replace("\n", "\r\n"), OTHER_SPEC + "\n\n"):
            self.living(other=text)
            self.change("c", self.DEPENDENT, depends=["first"])
            self.write("changes/undeclared/specs/" + OTHER, "# Other [SPEC-000000000009]\n\n## MODIFIED Purpose [DELTA-000000000501]\n"
                       "**Target:** SPEC-000000000009\n\n**Before:** Something else.\n\n**After:** Changed.\n")
            head, shown = self.shown(OTHER)
            self.assertEqual(shown, self.read("specs/" + OTHER), "byte for byte, and no other pending change counts")
            self.assertIn("as it stands in specs/", head)
            self.assertNotIn("carried out", head)

    def test_not_targeted_by_a_change_without_deltas(self):
        self.change("c", depends=["first"])
        self.assertEqual(self.shown(CAP)[1], RESTORED)
        self.assertEqual(self.fits("project", "c"), "")

    def test_no_specification_at_the_path(self):
        self.change("c", self.DEPENDENT, depends=["first"])
        out = self.refuses("project", "c", "product/none.md", says="no specification stands at specs/product/none.md", code=2)
        self.assertNotIn("=====", out)
        self.change("gone", HEAD.replace("Club lifecycle [SPEC-000000000001]", "Other [SPEC-000000000009]") + self.OTHER_REMOVED)
        self.change("c", self.DEPENDENT, depends=["first", "gone"])
        self.refuses("project", "c", OTHER, says="no specification stands at specs/" + OTHER, code=2)

    OTHER_REMOVED = ("## REMOVED Specification [DELTA-000000000601]\n**Target:** SPEC-000000000009\n\n**Before:** Something else.\n\n"
                     "**Reason:** x\n\n## REMOVED Requirements\n\n"
                     + op("### Requirement: Rule", 602, ident("REQ", 9), before="The system SHALL do x.\n\n#### Scenario: Case [SCN-000000000009]\n" + STEPS, reason="x"))

    def test_without_a_specification_only_the_targeted_ones(self):
        self.write("changes/first/specs/product/fees.md", new_spec(200))
        self.change("c", self.DEPENDENT, depends=["first"])
        self.assertEqual(self.fits("project", "c"), "===== specs/%s (with the change carried out) =====\n%s" % (CAP, self.BOTH))

    def test_not_targeted_while_a_prerequisite_does_not_fit(self):
        self.change("first", RESTORATION.replace("[SPEC-000000000001]", "[SPEC-000000000077]"))
        self.change("c", self.DEPENDENT, depends=["first"])
        out = self.refuses("project", "c", OTHER, says=("not shown", "prerequisite 'first' does not fit"))
        self.assertNotIn("Something else.", out)

    def test_targeted_and_moved_since(self):
        """The overview names the path where it stands, and that one shows it with the change carried out."""
        self.living(other=None)
        self.write("specs/product/new/place.md", LIVING)
        self.change("c", self.DEPENDENT, depends=["first"])
        os.remove(os.path.join(self.root, "specs", CAP))
        for path in ("product/new/place.md", CAP):
            head, text = self.shown(path)
            self.assertEqual((text, "specs/product/new/place.md (with the change carried out)" in head), (self.BOTH, True))


class ChangeThatDoesNotFit(Case):
    """Requirement: Showing a change that does not fit. `Other` is a technical specification here, and `Club lifecycle`
    a product specification."""

    TECHNICAL = "technical/other.md"
    OTHER_HEAD = "# Other [SPEC-000000000009]\n\n"
    WITHOUT_DELETION = LIVING.split("### Requirement: Club deletion")[0].rstrip("\n") + "\n"
    REFERS = OTHER_SPEC.replace("SHALL do x.", "SHALL do x as [%s] says." % REQ2)
    INSPECTION = "for inspection only"
    CARRIED = "with the change carried out"

    def setUp(self):
        super().setUp()
        self.living(other=None)
        self.write("specs/" + self.TECHNICAL, OTHER_SPEC)

    def removal(self, reason="x"):
        return HEAD + References.REMOVAL % reason

    def rule(self, before="The system SHALL do x.", after="The system SHALL do z."):
        """The statement of the technical `Rule` changed."""
        return self.OTHER_HEAD + modified(op("### Requirement: Rule", 5, ident("REQ", 9), before=before, after=after))

    def stale(self):
        return self.rule(before="The system SHALL do something else.")

    def parts(self, out):
        """The specifications printed: what the line above each says, and its text."""
        return {m[0]: (m[1], m[2]) for m in re.findall(r"^===== specs/(\S+) \(([^\n]*)\) =====\n(.*?)(?=^===== |\Z)", out, re.M | re.S)}

    def inspected(self, expected, *says, ask=()):
        """Exactly these product specifications are shown, for inspection only, and every problem is told."""
        out = self.refuses("project", "c", *ask, says=says)
        parts = self.parts(out)
        self.assertEqual({path: text for path, (_, text) in parts.items()}, expected, out)
        for path, (line, _) in parts.items():
            self.assertIn(self.INSPECTION, line)
        self.assertNotIn("(%s)" % self.CARRIED, out)
        self.assertIn("not the projected state", out)
        return out

    def withheld(self, *says, ask=()):
        """Nothing the change targets is printed, and every problem is told."""
        out = self.refuses("project", "c", *ask, says=says)
        self.assertEqual(self.parts(out), {}, out)
        for text in ("## Purpose\n", "## Requirements\n", self.INSPECTION, "(%s)" % self.CARRIED):
            self.assertNotIn(text, out)
        return out

    # ---- problems that leave the product specifications untouched

    def test_technical_reference_to_what_a_product_removal_removes(self):
        self.write("specs/" + self.TECHNICAL, self.REFERS)
        self.change("c", self.removal())
        problem = "specs/technical/other.md still refers to it: statement of requirement 'Rule' [REQ-000000000009]"
        self.inspected({CAP: self.WITHOUT_DELETION}, "the change removes requirement 'Club deletion' [REQ-000000000002]", problem)
        self.refuses("validate", "c", says=problem)
        self.refuses("consolidate", "c", says=("Not consolidated", problem))
        self.refuses("overview", "c", says=("no projected state for 'c'", "NOT PROJECTED"))

    def test_starting_point_of_a_technical_operation_that_no_longer_matches(self):
        self.write("changes/c/specs/" + self.TECHNICAL, self.stale())
        self.change("c", self.removal())
        out = self.inspected({CAP: self.WITHOUT_DELETION}, "what it expects of requirement 'Rule'", "specs/" + self.TECHNICAL)
        self.assertNotIn("## Purpose\nSomething else.", out)
        self.refuses("validate", "c", says="what it expects of requirement 'Rule'")
        self.refuses("consolidate", "c", says="Not consolidated")

    def test_target_of_a_technical_operation_that_is_gone(self):
        self.write("changes/c/specs/" + self.TECHNICAL, self.rule().replace(ident("REQ", 9), ident("REQ", 77)))
        self.change("c", self.removal())
        self.inspected({CAP: self.WITHOUT_DELETION}, "'REQ-000000000077' leads to nothing")

    def test_technical_reference_to_nothing_in_a_technical_delta(self):
        self.write("changes/c/specs/" + self.TECHNICAL, self.rule(after="It SHALL z as [%s] says." % ident("REQ", 77)))
        self.change("c", self.removal())
        self.inspected({CAP: self.WITHOUT_DELETION}, "'REQ-000000000077' leads to nothing")

    def test_problem_that_lies_in_the_resulting_technical_specification(self):
        self.write("specs/" + self.TECHNICAL, OTHER_SPEC + "\n### Requirement: Second [REQ-000000000019]\nThe system SHALL do y.\n")
        renamed = self.OTHER_HEAD + "## RENAMED Requirements\n\n" + op("### Requirement: Second", 5, ident("REQ", 19), before="Second", after="Rule")
        place = new_spec(200, "Storage")
        for path, delta, problem in ((self.TECHNICAL, renamed, "requirement 'Rule' would exist more than once"),
                                     ("technical/taken.md", place, "stands at specs/technical/taken.md already")):
            with self.subTest(problem):
                self.write("specs/technical/taken.md", new_spec_file(30, "Taken"))
                self.write("changes/c/specs/" + path, delta)
                self.change("c", self.removal())
                self.inspected({CAP: self.WITHOUT_DELETION}, problem)
                os.remove(os.path.join(self.root, "changes/c/specs", path))

    def test_every_product_specification_the_change_targets(self):
        """One created, one changed and one removed, beside a problem in a technical one."""
        self.write("specs/product/third.md", new_spec_file(8, "Third"))
        self.write("changes/c/specs/product/third.md", "# Third [SPEC-000000000008]\n\n## REMOVED Specification [DELTA-000000000601]\n"
                   "**Target:** SPEC-000000000008\n\n**Before:** What it is about.\n\n**Reason:** x\n\n## REMOVED Requirements\n\n"
                   + op("### Requirement: Third rule", 602, ident("REQ", 8), reason="x",
                        before="The system SHALL charge a fee.\n\n#### Scenario: Case [SCN-000000000008]\n" + STEPS))
        self.write("changes/c/specs/product/fees.md", new_spec(200))
        self.change("c", self.removal())
        self.fits()
        self.write("changes/c/specs/" + self.TECHNICAL, self.stale())
        out = self.refuses("project", "c", says="what it expects of requirement 'Rule'")
        parts = self.parts(out)
        self.assertEqual(sorted(parts), [CAP, "product/fees.md", "product/third.md"])
        self.assertEqual(parts["product/fees.md"][1], new_spec_file(200))
        self.assertEqual(parts[CAP][1], self.WITHOUT_DELETION)
        self.assertEqual(parts["product/third.md"][1].strip(), "(the specification is removed)")

    def test_reference_in_the_reason_of_a_product_removal(self):
        self.change("c", self.removal("see [%s]" % ident("REQ", 77)))
        problem = "refers to an element in its reason: 'REQ-000000000077' leads to nothing"
        self.inspected({CAP: self.WITHOUT_DELETION}, problem)
        self.refuses("validate", "c", says=problem)

    def test_reference_that_was_there_before_withholds_nothing(self):
        before = "How a club is archived, as [%s] says" % ident("REQ", 77)
        living = LIVING.replace("How a club is archived", before)
        self.assertNotEqual(living, LIVING)
        self.living(living, other=None)
        self.write("changes/c/specs/" + self.TECHNICAL, self.stale())
        self.change("c", self.removal())
        out = self.inspected({CAP: self.WITHOUT_DELETION.replace("How a club is archived", before)}, "what it expects of requirement 'Rule'")
        self.assertNotIn("leads to nothing", out)

    # ---- a product result that is not established

    def test_product_reference_to_what_is_removed(self):
        self.living(LIVING.replace("- **THEN** the club transitions to `Archived`", "- **THEN** [%s] holds" % REQ2), other=None)
        self.write("specs/" + self.TECHNICAL, self.REFERS)
        self.change("c", self.removal())
        self.withheld("specs/technical/other.md still refers to it", "specs/%s still refers to it" % CAP)

    def test_product_reference_in_a_specification_the_change_does_not_target(self):
        self.write("specs/product/third.md", OTHER_SPEC.replace("000000000009", "000000000008").replace("do x.", "do x as [%s] says." % REQ2))
        self.change("c", self.removal())
        self.withheld("specs/product/third.md still refers to it")

    def test_delta_in_the_technical_collection_for_a_product_element(self):
        archiving = "The system SHALL allow an owner of a club to archive it.\n"
        self.write("changes/c/specs/technical/lifecycle.md", HEAD + modified(op(
            "### Requirement: Club archiving", 7, REQ1, before=archiving, after="The system SHALL archive nothing.")))
        self.change("c", self.removal())
        self.assertNotIn("archive nothing", self.withheld("disagree on the kind"))

    def test_product_element_in_a_delta_for_a_technical_specification(self):
        self.write("changes/c/specs/" + self.TECHNICAL, self.OTHER_HEAD + modified(restate(7)))
        self.change("c", new_spec(200), cap="product/fees.md")
        self.withheld("the specification of the delta does not hold requirement 'Club deletion'")

    def test_product_operation_whose_starting_point_no_longer_matches(self):
        self.change("c", HEAD + modified(restate(before="The system SHALL y.")))
        self.write("changes/c/specs/product/fees.md", new_spec(200))
        self.withheld("what it expects of requirement 'Club deletion'")

    def test_delta_whose_operations_are_not_run(self):
        for name, delta in (("malformed", self.rule().replace("**After:**", "**Afterwards:**")), ("draft", without_ids(self.rule())),
                            ("earlier", "## MODIFIED Requirements\n\n### Requirement: Rule\nThe system SHALL x.\n"),
                            ("no such specification", self.rule().replace("[SPEC-000000000009]", "[SPEC-000000000077]")),
                            ("damaged target", self.rule().replace(ident("REQ", 9), "REQ-00000009")),
                            ("below a product requirement", self.OTHER_HEAD + modified("### Requirement: Club archiving [%s]\n\n" % REQ1, op(
                                "#### MODIFIED Scenario: S", 6, ident("SCN", 77), before="x", after=STEPS)))):
            with self.subTest(name):
                self.write("changes/c/specs/" + self.TECHNICAL, delta)
                self.change("c", self.removal())
                self.withheld("specs/" + self.TECHNICAL)

    def test_identity_that_a_technical_delta_takes(self):
        self.write("changes/c/specs/technical/storage.md", new_spec(200, "Storage").replace(ident("SCN", 200), SCN1))
        self.change("c", self.removal())
        self.withheld("is already established")

    def test_problem_recorded_without_what_it_affects(self):
        self.write("changes/c/specs/" + self.TECHNICAL, self.rule())
        self.change("c", self.removal())
        self.fits()
        run = hive.Carrying.run
        for problem in ("something nobody classified", hive.Problem("something nobody classified", "stale")):
            def unknown(carrying):
                out = run(carrying)
                out.deltas[self.TECHNICAL].problems.append(problem)
                out.state = None
                return out
            with patch.object(hive.Carrying, "run", unknown):
                self.withheld("something nobody classified")

    def test_prerequisite_that_does_not_fit(self):
        self.change("first", RESTORATION.replace("[SPEC-000000000001]", "[SPEC-000000000077]"))
        self.change("c", self.removal(), depends=["first"])
        self.withheld("no projected state", "prerequisite 'first' does not fit")
        self.refuses("project", "c", "--base", says="prerequisite 'first' does not fit")

    # ---- one specification

    def test_one_specification_gets_the_answer_of_the_whole_change(self):
        self.write("changes/c/specs/" + self.TECHNICAL, self.stale())
        self.write("changes/c/specs/product/fees.md", new_spec(200))
        self.change("c", self.removal())
        problem = "what it expects of requirement 'Rule'"
        for path in (CAP, "specs/" + CAP):
            self.inspected({CAP: self.WITHOUT_DELETION}, problem, ask=(path,))
        self.withheld_technical(problem)
        self.change("c", HEAD + modified(restate(before="The system SHALL y.")))
        for path in (CAP, "product/fees.md", self.TECHNICAL):
            self.withheld("what it expects of requirement 'Club deletion'", problem, ask=(path,))

    def withheld_technical(self, problem):
        out = self.refuses("project", "c", self.TECHNICAL, says=(problem, "specs/" + self.TECHNICAL))
        self.assertEqual(self.parts(out), {}, out)
        self.assertNotIn("Something else.", out)

    # ---- the state before the change

    def base(self, *ask):
        out = self.fits("project", "c", *ask, "--base")
        for line, _ in self.parts(out).values():
            self.assertEqual(line, "before the change")
        return out

    def test_state_before_the_change_is_the_same_whether_or_not_it_fits(self):
        self.change("first", RESTORATION)
        self.write("changes/c/specs/product/fees.md", new_spec(200))
        answers = []
        for product, technical in ((modified(restate()), self.rule()), (modified(restate()), self.stale()),
                                   (modified(restate(before="The system SHALL y.")), self.rule())):
            self.write("changes/c/specs/" + self.TECHNICAL, technical)
            self.change("c", HEAD + product, depends=["first"])
            answers.append([self.base(), self.base(CAP), self.base(self.TECHNICAL), self.base("product/fees.md")])
        self.assertEqual(self.run_tool("validate", "c")[0], 1)
        self.assertEqual(answers[1], answers[0])
        self.assertEqual(answers[2], answers[0])
        parts = self.parts(answers[0][0])
        self.assertEqual({path: text for path, (_, text) in parts.items()},
                         {CAP: RESTORED, self.TECHNICAL: OTHER_SPEC, "product/fees.md": "(the specification does not exist yet)\n"})

    def test_state_before_the_change_for_a_draft(self):
        self.change("c", without_ids(self.removal()))
        self.assertEqual(self.parts(self.base())[CAP][1], LIVING)
        self.change("c", without_ids(new_spec(200)).replace("**Creates:** SPEC-000000000200\n", ""), cap="product/fees.md")
        self.assertIn("does not exist yet", self.base("product/fees.md"))

    def test_delta_that_does_not_say_which_specification_it_is_for(self):
        self.write("changes/c/specs/" + self.TECHNICAL, self.rule().replace("[SPEC-000000000009]", "[SPEC-000000000077]"))
        self.change("c", self.removal())
        out = self.refuses("project", "c", "--base", says=("changes/c/specs/" + self.TECHNICAL, "SPEC-000000000077"))
        self.assertEqual({path: text for path, (_, text) in self.parts(out).items()}, {CAP: LIVING})
        self.assertEqual(self.parts(self.base(CAP))[CAP][1], LIVING)

    # ---- what stays as it was

    def test_specification_the_change_does_not_target_is_not_affected(self):
        self.write("specs/product/third.md", new_spec_file(8, "Third"))
        self.write("changes/c/specs/" + self.TECHNICAL, self.rule())
        self.change("c", self.removal())
        fitting = self.fits("project", "c", "product/third.md")
        self.write("changes/c/specs/" + self.TECHNICAL, self.stale())
        self.assertEqual(self.fits("project", "c", "product/third.md"), fitting)
        self.assertIn(new_spec_file(8, "Third"), fitting)

    def test_change_that_fits(self):
        self.write("changes/c/specs/" + self.TECHNICAL, self.rule())
        self.change("c", self.removal())
        line = "===== specs/%s (" + self.CARRIED + ") =====\n%s"
        product, technical = line % (CAP, self.WITHOUT_DELETION), line % (self.TECHNICAL, OTHER_SPEC.replace("do x.", "do z."))
        self.assertEqual(self.fits("project", "c"), product + technical)
        self.assertEqual(self.fits("project", "c", self.TECHNICAL), technical)


class Overview(Case):
    """Requirement: Overview of the specifications."""

    PURPOSE = "How a club is archived and deleted, and who may do it."
    DEEP = "technical/a/b/storage.md"

    def setUp(self):
        super().setUp()
        self.living()
        self.write("specs/" + self.DEEP, new_spec_file(20, "Storage"))

    def entry(self, out, path):
        """The line of a specification and what stands below it, up to the next one."""
        found = re.findall(r"^specs/%s: .*\n(?:  .*\n?)*" % re.escape(path), out, re.M)
        self.assertEqual(len(found), 1, "%s in:\n%s" % (path, out))
        return found[0]

    def listed(self, out):
        return re.findall(r"^specs/(\S+): ", out, re.M)

    def groups(self, out):
        """The specifications listed under each heading in capitals."""
        return {part.split("\n", 1)[0]: self.listed(part) for part in out.split("\n\n") if re.match(r"[A-Z]{4}", part)}

    def test_every_specification(self):
        out = self.fits("overview")
        self.assertEqual(self.groups(out), {"PRODUCT": [CAP, OTHER], "TECHNICAL": [self.DEEP]})
        self.assertEqual(self.entry(out, CAP), "specs/%s: Club lifecycle [SPEC-000000000001]\n  %s\n" % (CAP, self.PURPOSE))
        self.assertEqual(self.entry(out, self.DEEP), "specs/%s: Storage [SPEC-000000000020]\n  What it is about.\n" % self.DEEP)
        self.assertNotRegex(out, r"REQ-|SCN-|Club archiving|Rule")

    def test_a_specification_without_an_id_and_a_purpose_of_several_lines(self):
        self.living(other=without_ids(OTHER_SPEC).replace("Something else.", "Something else.\n\n- one\n- two"))
        entry = self.entry(self.fits("overview"), OTHER)
        self.assertEqual(entry, "specs/%s: Other\n  Something else.\n  \n  - one\n  - two\n" % OTHER)

    def test_one_collection(self):
        self.assertEqual(self.groups(self.fits("overview", "--kind", "product")), {"PRODUCT": [CAP, OTHER]})
        self.assertEqual(self.groups(self.fits("overview", "--kind", "technical")), {"TECHNICAL": [self.DEEP]})
        shutil.rmtree(os.path.join(self.root, "specs", "technical"))
        self.assertIn("TECHNICAL\n(none)\n", self.fits("overview", "--kind", "technical"))

    def test_without_a_change(self):
        self.change("c", HEAD + op("## RENAMED Specification", 1, SPEC1, before="Club lifecycle", after="Clubs"))
        out = self.fits("overview")
        self.assertIn("as they stand in specs/", out)
        self.assertIn(": Club lifecycle [", self.entry(out, CAP))
        self.assertNotIn("Clubs", out)

    def changed(self):
        """The change `c` on `first`: between them they create, remove, rename and restate; `third` is neither."""
        self.change("first", new_spec(200), cap="product/fees.md")
        self.write("changes/first/specs/" + OTHER, "# Other [SPEC-000000000009]\n\n" + ProjectedState.OTHER_REMOVED)
        self.change("c", HEAD + op("## RENAMED Specification", 1, SPEC1, before="Club lifecycle", after="Clubs")
                    + op("## MODIFIED Purpose", 2, SPEC1, before=self.PURPOSE, after="What becomes of a club.")
                    + "## ADDED Requirements\n\n" + op("### Requirement: New rule", 3, creates=ident("REQ", 300), body="It SHALL z."),
                    depends=["first"])
        self.change("third", new_spec(400, "Undeclared"), cap="product/undeclared.md")

    def test_with_a_change(self):
        self.changed()
        out = self.fits("overview", "c")
        self.assertIn("with the deltas of 'c' and of its prerequisites (first) carried out", out)
        self.assertEqual(self.groups(out), {"PRODUCT": [CAP, "product/fees.md"], "TECHNICAL": [self.DEEP]})
        self.assertEqual(self.entry(out, CAP), "specs/%s: Clubs [SPEC-000000000001]\n  What becomes of a club.\n" % CAP)
        self.assertIn("Fees [SPEC-000000000200]\n  What it is about.", self.entry(out, "product/fees.md"))
        self.assertNotIn("Undeclared", out)

    def unprojected(self, *says, behind, shown=()):
        """No projected state: it says why, marks exactly these specifications, and shows them as they stand."""
        out = self.refuses("overview", "c", says=("no projected state for 'c'",) + says)
        self.assertNotIn("carried out.", out.split("NOT PROJECTED")[0].split("\n")[0])
        self.assertEqual({p for p in self.listed(out) if "NOT PROJECTED" in self.entry(out, p)}, set(behind))
        self.assertEqual(self.listed(out), [CAP, OTHER, self.DEEP])
        self.assertIn(": Club lifecycle [", self.entry(out, CAP))
        self.assertIn(self.PURPOSE, self.entry(out, CAP))
        return out

    RENAMED = HEAD + op("## RENAMED Specification", 1, SPEC1, before="%s", after="Clubs")

    def test_a_delta_does_not_fit(self):
        self.change("first", "# Other [SPEC-000000000009]\n\n" + op("## MODIFIED Purpose", 700, ident("SPEC", 9), before="Something else.", after="Other."),
                    cap=OTHER)
        self.write("changes/first/specs/product/fees.md", new_spec(200))
        # The delta stands at another path than its specification: the ID says which one it concerns.
        self.change("c", self.RENAMED % "Club life", depends=["first"], cap="product/earlier.md")
        out = self.unprojected("changes/c/specs/product/earlier.md: ", behind=(CAP, OTHER))
        self.assertIn("Not shown, because no specification in specs/ belongs to it: changes/first/specs/product/fees.md", out)

    def test_a_prerequisite_does_not_fit(self):
        self.change("first", HEAD + op("## MODIFIED Purpose", 700, SPEC1, before="Not this.", after="Other."))
        self.change("c", new_spec(200), depends=["first"], cap="product/fees.md")
        self.unprojected("prerequisite 'first' does not fit", "Not shown, because no specification in specs/ belongs to it: changes/c/specs/product/fees.md",
                         behind=(CAP,))

    def test_specifications_without_ids(self):
        self.living(other=without_ids(OTHER_SPEC))
        self.change("c", self.RENAMED % "Club lifecycle")
        self.unprojected("lack IDs", "specs/" + OTHER, behind=(CAP,))
        shutil.rmtree(os.path.join(self.root, "changes"))
        self.change("first")
        self.change("c", depends=["first"])
        self.fits("overview", "c")          # no delta, so nothing would have to be carried out
        self.change("first", self.RENAMED % "Club lifecycle")
        self.unprojected("lack IDs", behind=(CAP,))

    def test_a_draft_that_names_no_specification(self):
        self.change("c", "## MODIFIED Purpose\n**After:**\nNew.\n")
        self.unprojected("it is not completed", behind=(CAP,))

    def test_names_of_requirements(self):
        self.changed()
        out = self.fits("overview", "c", "--names", "specs/" + CAP, self.DEEP)
        self.assertIn("with the deltas of 'c' and of its prerequisites (first) carried out", out)
        self.assertEqual(self.listed(out), [CAP, self.DEEP])
        self.assertEqual(self.entry(out, CAP), "specs/%s: Clubs [SPEC-000000000001]\n  - Club archiving [REQ-000000000001]\n"
                         "  - Club deletion [REQ-000000000002]\n  - New rule [REQ-000000000300]\n" % CAP)
        self.assertIn("  - Storage rule [REQ-000000000020]\n", self.entry(out, self.DEEP))
        self.assertNotRegex(out, r"SHALL|SCN-|Scenario|WHEN")
        self.assertNotIn("New rule", self.fits("overview", "--names", CAP))

    def test_names_without_a_projected_state(self):
        self.change("c", self.RENAMED % "Club life")
        out = self.refuses("overview", "c", "--names", CAP, OTHER, says="no projected state for 'c'")
        self.assertEqual([("NOT PROJECTED" in self.entry(out, p)) for p in (CAP, OTHER)], [True, False])
        self.assertIn("Club archiving", self.entry(out, CAP))

    def test_a_requirement_that_cannot_be_read_is_not_passed_over(self):
        self.living(LIVING.replace("### Requirement: Club deletion", "### Requirement Club deletion"))
        self.refuses("overview", "--names", CAP, says=("Club archiving", "not read: unexpected heading '### Requirement Club deletion"))

    def test_selected_specification_that_does_not_exist(self):
        self.changed()
        out = self.refuses("overview", "c", "--names", OTHER, CAP, "product/none.md",
                           says=["specs/%s: no such specification in this state" % p for p in (OTHER, "product/none.md")])
        self.assertIn("New rule", self.entry(out, CAP))
        self.fits("overview", "--names", OTHER)

    def test_specification_without_a_purpose(self):
        for text in (OTHER_SPEC.replace("## Purpose\nSomething else.\n\n", ""), OTHER_SPEC.replace("Something else.", " ")):
            self.living(other=text)
            entry = self.entry(self.refuses("overview"), OTHER)
            self.assertEqual(entry, "specs/%s: Other [SPEC-000000000009]\n  (no Purpose)\n" % OTHER)

    def test_specification_outside_both_collections(self):
        self.write("specs/legacy/rules.md", new_spec_file(30, "Rules"))
        for options in ((), ("--kind", "product"), ("--kind", "technical")):
            out = self.refuses("overview", *options)
            self.assertEqual(self.groups(out)["WITHOUT A KIND, outside specs/product/ and specs/technical/"], ["legacy/rules.md"])

    def test_a_collection_and_names_do_not_go_together(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as stop:
            hive.main(["--root", self.root, "overview", "--kind", "product", "--names", CAP])
        self.assertEqual(stop.exception.code, 2)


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
        self.assertIn("REFERRED TO IN\n  specs/product/clubs/lifecycle.md: statement of requirement 'Club deletion' [REQ-000000000002]\n\n",
                      self.run_tool("related", ident("REQ", 77))[1])

    def test_reference_that_is_not_valid(self):
        for value, said in (("REQ-00000000009", "not a well-formed ID"), ("DELTA-000000000001", "the ID of an operation")):
            self.judge(HEAD + modified(restate(after="It SHALL x as [%s] says." % value)), said)
        self.write("specs/product/copy.md", OTHER_SPEC.replace("SPEC-000000000009", "SPEC-000000000008").replace("SCN-000000000009", "SCN-000000000008"))
        self.judge(HEAD + modified(restate(after="It SHALL x as [REQ-000000000009] says.")), "more than one element", "in specs/product/other.md", "in specs/product/copy.md")
        os.remove(os.path.join(self.root, "specs", "product", "copy.md"))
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
                   "specs/product/other.md still refers to it: statement of requirement 'Rule' [REQ-000000000009]", other=other)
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
        self.assertEqual(head, "requirement 'Rule' [REQ-000000000009] in specs/product/other.md\n")
        self.assertEqual(to, "  specs/product/clubs/lifecycle.md: rationale of requirement 'Club deletion' [REQ-000000000002]\n"
                             "  changes/c/specs/product/clubs/lifecycle.md: statement of MODIFIED requirement 'Club archiving' [DELTA-000000000001]\n")
        self.assertIn("  requirement 'Club archiving' [REQ-000000000001] in specs/product/clubs/lifecycle.md  (specs/product/other.md: scenario of scenario 'Case'", frm)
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
        self.change("c", new_spec(200), cap="product/billing/fees.md")
        self.write("changes/c/specs/" + OTHER, REMOVE_OTHER)
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)
        self.assertEqual(self.read("specs/product/billing/fees.md"), new_spec_file(200))
        self.assertFalse(self.exists("specs/" + OTHER))

    def test_dry_run_changes_nothing(self):
        self.change("c", RESTORATION)
        self.assertIn("would be changed: specs/" + CAP, self.fits("consolidate", "c", "--dry-run"))

    def test_identical_specification_at_the_path_is_refused_for_an_ordinary_change(self):
        self.change("c", new_spec(200), cap="product/billing/fees.md")
        self.write("specs/product/billing/fees.md", new_spec_file(200))
        self.refuses("consolidate", "c", says="a specification stands at specs/product/billing/fees.md already")


class PuttingBack(Case):
    """Requirement: Putting a consolidation back."""

    @staticmethod
    def noted(text):
        """The specification with a line in its Purpose that is in no commit."""
        return text.replace("and who may do it.\n", "and who may do it.  \nA line that is in no commit.\n")

    CHILD = """
import importlib.util, os, sys, time
script, root, folder, marker = sys.argv[1:]
spec = importlib.util.spec_from_file_location("hive", script)
hive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hive)
real = os.replace
def replace_and_wait(a, b):
    real(a, b)
    open(marker, "w").close()
    time.sleep(60)
os.replace = replace_and_wait
hive.main(["--root", root, "consolidate", "c", "--put-back", folder])
"""

    def setUp(self):
        super().setUp()
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        self.outside = os.path.realpath(outside.name)
        patcher = patch.object(tempfile, "tempdir", self.outside)       # where the script makes its folder
        patcher.start()
        self.addCleanup(patcher.stop)
        self.living(self.noted(LIVING))
        self.change("c", RESTORATION)                                   # changes one specification,
        self.write("changes/c/specs/product/billing/fees.md", new_spec(200))    # creates one,
        self.write("changes/c/specs/" + OTHER, REMOVE_OTHER)            # and deletes one

    def kept(self):
        return [os.path.join(self.outside, n) for n in sorted(os.listdir(self.outside))]

    def consolidated(self):
        """Consolidates so that it can be put back. Returns the folder the report names."""
        code, out = self.run_tool("consolidate", "c", "--keep")
        self.assertEqual(code, 0, out)
        self.assertEqual(len(self.kept()), 1, out)
        self.assertIn(self.kept()[0], out)
        return self.kept()[0]

    def specs(self):
        return {p: h for p, h in self.tree().items() if p.startswith("specs/")}

    def test_consolidation_that_can_be_put_back(self):
        before = self.tree()
        folder = self.consolidated()
        after = self.tree()
        self.assertEqual({p for p in set(before) | set(after) if before.get(p) != after.get(p)},
                         {"specs/" + CAP, "specs/product/billing/fees.md", "specs/" + OTHER})
        self.assertEqual(self.read("specs/" + CAP), self.noted(RESTORED))
        self.assertEqual(self.read("specs/product/billing/fees.md"), new_spec_file(200))
        self.assertFalse(self.exists("specs/" + OTHER))
        self.assertFalse(folder.startswith(os.path.realpath(self.root) + os.sep))

    def test_without_the_option_nothing_is_kept(self):
        code, out = self.run_tool("consolidate", "c")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.kept(), [])
        self.assertEqual(self.read("specs/" + CAP), self.noted(RESTORED))

    def test_dry_run_keeps_nothing(self):
        self.fits("consolidate", "c", "--dry-run", "--keep")
        self.assertEqual(self.kept(), [])

    def test_temporary_directory_inside_the_project_is_refused(self):
        """Nothing is kept inside the project, also when the environment names a folder there (TMPDIR)."""
        for inside in ("tmp", os.path.join("changes", "c"), ""):
            with self.subTest(inside or "the root itself"):
                folder = os.path.join(self.root, inside)
                os.makedirs(folder, exist_ok=True)
                with patch.object(tempfile, "tempdir", folder):
                    out = self.refuses("consolidate", "c", "--keep", says=("outside the project", "Nothing was changed"), code=2)
                self.assertNotIn("consolidated", out.replace("Not consolidated", ""))
        done = subprocess.run([sys.executable, SCRIPT, "--root", self.root, "consolidate", "c", "--keep"], capture_output=True,
                              text=True, env=dict(os.environ, TMPDIR=os.path.join(self.root, "tmp")))    # as an agent would meet it
        self.assertEqual(done.returncode, 2, done.stdout + done.stderr)
        self.assertIn("outside the project", done.stderr)
        self.assertEqual(os.listdir(os.path.join(self.root, "tmp")), [])
        self.assertEqual(self.read("specs/" + CAP), self.noted(LIVING))
        self.assertEqual(self.run_tool("consolidate", "c", "--keep")[0], 0)     # and with a place outside it is consolidated

    def test_consolidation_that_is_refused_or_fails_keeps_nothing(self):
        self.write("changes/d/idea.md", idea())
        self.write("changes/d/specs/" + OTHER, REMOVE_OTHER.replace("Something else.", "Something."))
        self.refuses("consolidate", "d", "--keep", says="Nothing was changed")
        self.assertEqual(self.kept(), [])
        shutil.rmtree(os.path.join(self.root, "changes", "d"))
        before, real, calls = self.tree(), os.replace, []
        self.addCleanup(setattr, os, "replace", real)

        def failing(a, b):
            calls.append(b)
            if len(calls) == 2:
                raise OSError("disk full")
            return real(a, b)
        os.replace = failing
        code, out = self.run_tool("consolidate", "c", "--keep")
        self.assertEqual(code, 1, out)
        self.assertIn("disk full", out)
        self.assertEqual(self.tree(), before)
        self.assertEqual(self.kept(), [])

    def test_consolidation_put_back(self):
        before = self.tree()
        folder = self.consolidated()
        code, out = self.run_tool("consolidate", "c", "--put-back", folder)
        self.assertEqual(code, 0, out)
        self.assertEqual(self.tree(), before)                           # byte for byte, the line in no commit included
        self.assertFalse(self.exists("specs/product/billing"), "the folder of the created specification stays")
        self.assertEqual(self.kept(), [])
        self.assertIn("What was kept in %s was removed" % folder, out)

    def test_specification_changed_since_the_consolidation(self):
        def edited():
            self.write("specs/" + CAP, self.read("specs/" + CAP) + "\nWritten by somebody else since.\n")

        def gone():
            os.remove(os.path.join(self.root, "specs", "product", "billing", "fees.md"))

        def there_again():
            self.write("specs/" + OTHER, OTHER_SPEC)
        for change, path in ((edited, CAP), (gone, "product/billing/fees.md"), (there_again, OTHER)):
            with self.subTest(path):
                folder = self.consolidated()
                change()
                out = self.refuses("consolidate", "c", "--put-back", folder, says=("Not put back", "specs/" + path, folder))
                for other in {CAP, "product/billing/fees.md", OTHER} - {path}:
                    self.assertNotIn("specs/" + other, out)
                self.assertEqual(self.kept(), [folder])
                shutil.rmtree(folder)
                shutil.rmtree(os.path.join(self.root, "specs"))
                self.living(self.noted(LIVING))

    def test_change_folder_no_longer_complete(self):
        for left in ("changes/c/specs", "changes/c", "changes"):
            with self.subTest(left):
                before = self.specs()
                folder = self.consolidated()
                shutil.rmtree(os.path.join(self.root, left))
                code, out = self.run_tool("consolidate", "c", "--put-back", folder)
                self.assertEqual(code, 0, out)
                self.assertEqual(self.specs(), before)
                self.assertEqual(self.kept(), [])
                self.change("c", RESTORATION)
                self.write("changes/c/specs/product/billing/fees.md", new_spec(200))
                self.write("changes/c/specs/" + OTHER, REMOVE_OTHER)
        folder = self.consolidated()
        shutil.rmtree(os.path.join(self.root, "changes", "c", "specs"))
        self.write("specs/" + CAP, self.read("specs/" + CAP) + "\nSince.\n")
        self.refuses("consolidate", "c", "--put-back", folder, says=("Not put back", "specs/" + CAP))

    def test_nothing_to_put_back(self):
        nowhere = os.path.join(self.outside, "nothing-here")
        self.refuses("consolidate", "c", "--put-back", nowhere, says=("Not put back", "Nothing was changed"))
        self.assertEqual(self.run_tool("consolidate", "c")[0], 0)                   # not so that it can be put back
        self.refuses("consolidate", "c", "--put-back", nowhere, says="Not put back")
        shutil.rmtree(os.path.join(self.root, "specs"))
        self.living(self.noted(LIVING))
        folder = self.consolidated()
        self.write("changes/d/idea.md", idea())
        self.refuses("consolidate", "d", "--put-back", folder, says=("Not put back", "Nothing was changed"))     # another change
        self.assertEqual(self.kept(), [folder])
        self.assertEqual(self.run_tool("consolidate", "c", "--put-back", folder)[0], 0)
        self.refuses("consolidate", "c", "--put-back", folder, says=("Not put back", "Nothing was changed"))     # a second request

    def test_staging_directory_of_a_migration_unit(self):
        self.write("changes/%s/specs/product/u/a.md" % UNIT, new_spec(600, "Part"))
        self.refuses("consolidate", UNIT, "--keep", says=("Not consolidated", "migration unit", "Nothing was changed"))
        self.assertEqual(self.kept(), [])
        folder = self.consolidated()
        with open(os.path.join(folder, "consolidation.json"), encoding="utf-8") as f:
            record = f.read()
        with open(os.path.join(folder, "consolidation.json"), "w", encoding="utf-8") as f:
            f.write(record.replace('"c"', json.dumps(UNIT)))        # even with a folder that names it
        self.assertIn(json.dumps(UNIT), record.replace('"c"', json.dumps(UNIT)))
        self.refuses("consolidate", UNIT, "--put-back", folder, says=("Not put back", "migration unit", "Nothing was changed"))

    def test_putting_back_fails_midway(self):
        for error in (OSError("disk full"), KeyboardInterrupt()):
            with self.subTest(type(error).__name__):
                folder = self.consolidated()
                consolidated, real, calls = self.tree(), os.replace, []

                def failing(a, b):
                    calls.append(b)
                    if len(calls) == 2:
                        raise error
                    return real(a, b)
                os.replace = failing
                try:
                    code, out = self.run_tool("consolidate", "c", "--put-back", folder)
                finally:
                    os.replace = real
                self.assertEqual(len(calls), 2, "the second file was never reached")
                self.assertEqual(code, 1, out)
                self.assertIn("Not put back", out)
                self.assertIn(folder, out)
                self.assertEqual(self.tree(), consolidated)
                self.assertEqual(self.kept(), [folder])
                code, out = self.run_tool("consolidate", "c", "--put-back", folder)     # and it can still be put back
                self.assertEqual(code, 0, out)

    def test_put_back_only_when_every_specification_is_as_the_consolidation_left_it_in_the_same_run(self):
        """The comparison is made by the run that writes: nothing kept from an earlier run says that it was made."""
        folder = self.consolidated()
        self.refuses("consolidate", "c", "--put-back", folder, "--dry-run", code=2)
        self.write("specs/" + CAP, self.read("specs/" + CAP) + "\nSince.\n")
        self.refuses("consolidate", "c", "--put-back", folder, says="Not put back")
        self.refuses("consolidate", "c", "--put-back", folder, says="Not put back")

    def test_process_killed_while_it_puts_back(self):
        """Putting back that cannot be undone: nothing more is claimed than for a consolidation, and what was kept stays."""
        before = self.specs()
        folder = self.consolidated()
        with tempfile.TemporaryDirectory() as outside:
            marker = os.path.join(outside, "first-file-is-in-place")
            process = subprocess.Popen([sys.executable, "-c", self.CHILD, SCRIPT, self.root, folder, marker],
                                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try:
                end = time.monotonic() + 20
                while not os.path.exists(marker) and process.poll() is None and time.monotonic() < end:
                    time.sleep(0.01)
                there = os.path.exists(marker)
            finally:
                process.kill()
                process.wait()
        self.assertTrue(there, "the marker never came: the process was not killed where the test says")
        self.assertEqual(process.returncode, -signal.SIGKILL)
        self.assertEqual(self.kept(), [folder])
        self.assertNotEqual(self.specs(), before)                       # one file is back, the others are not
        done = subprocess.run([sys.executable, SCRIPT, "--root", self.root, "consolidate", "c", "--put-back", folder],
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("Not put back", done.stdout)
        self.assertEqual(self.kept(), [folder])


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
        self.write("changes/c/specs/product/billing/fees.md", without_ids(re.sub(r"\*\*Creates:\*\*.*\n", "", new_spec(200))))
        self.write("changes/c/specs/" + OTHER, "## REMOVED Specification\n**Reason:** gone\n\n## REMOVED Requirements\n\n### Requirement: Rule\n**Reason:** gone\n")
        self.write("specs/product/third.md", OTHER_SPEC.replace("000000000009", "000000000008").replace("- **THEN** y\n", "- **THEN** y\n\n#### Scenario: More [SCN-000000000007]\n" + STEPS)
                   .replace("do x.\n", "do x.\n\n**Rationale:** Old.\n"))
        third = "## MODIFIED Requirements\n\n### Requirement: Rule\n\n#### REMOVED Rationale\n**Reason:** gone\n\n#### REMOVED Scenario: More\n**Reason:** gone\n"
        self.write("changes/c/specs/product/third.md", third)
        drafts = {cap: self.read("changes/c/specs/" + cap) for cap in (CAP, "product/billing/fees.md", OTHER, "product/third.md")}
        specs = {p: h for p, h in self.tree().items() if p.startswith("specs/")}
        code, out = self.run_tool("assign", "c")
        self.assertEqual(code, 0, out)
        self.fits()
        self.assertEqual({p: h for p, h in self.tree().items() if p.startswith("specs/")}, specs)
        for cap, draft in drafts.items():
            completed = self.read("changes/c/specs/" + cap)
            self.assertNotEqual(completed, draft)
            title = [] if cap == "product/billing/fees.md" else [{CAP: "# Club lifecycle"}.get(cap, "# Other")]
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
                                          "changes/c/specs/product/other.md, line 8: requirement 'Nope' is not in specs/product/other.md"))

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
        self.refuses("assign", "c", says=("more than one element", "in specs/product/other.md"))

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
        self.change("c", self.ADDS % "New", cap="product/nowhere.md")
        os.remove(os.path.join(self.root, "changes/c/specs/" + CAP))
        self.refuses("assign", "c", says="there is no specification at specs/product/nowhere.md")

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
            "incomplete removal": ("## REMOVED Specification\n**Reason:** x\n", "does not list requirement"),
            "requirement twice in a new specification": (twice + (self.ADDS % "New").split("\n\n", 1)[1], "requirement 'New' exists more than once", "product/new.md"),
            "scenario twice in a new specification": (twice + "#### Scenario: s\n" + STEPS, "scenario 's' exists more than once", "product/new.md"),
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
        self.change("b", new_spec(200), cap="product/billing/fees.md")

    def faults(self, *says, count=1):
        out = self.refuses("validate", says=says)
        self.assertIn("%d fault(s)" % count, out)
        return out

    def test_without_a_fault(self):
        self.assertIn("No fault found in 2 specification(s) and 2 pending change(s)", self.fits("validate"))

    def test_missing_id(self):
        self.living(other=OTHER_SPEC.replace(" [SCN-000000000009]", ""))
        out = self.faults("specs/product/other.md", "scenario 'Case' of 'Rule'", "Waiting", "neither fitting nor not fitting: a, b")
        self.assertNotIn("changes/", out)
        self.assertNotIn("specs/" + CAP, out)

    def test_earlier_format(self):
        self.living(other=without_ids(OTHER_SPEC))
        self.change("b", NotInThePresentFormat.EARLIER["'**Reason**:'"], cap="product/billing/fees.md")
        self.faults("specs/product/other.md: is in the earlier format", "changes/b/specs/product/billing/fees.md: it is written in the earlier format", count=2)
        self.living()
        self.assertNotIn("upgrade", self.faults("earlier format", "Hive's `specify` skill defines the change again"))

    def test_reference_by_title_and_path(self):
        self.living(other=OTHER_SPEC.replace("do x.", "do x as `Club deletion` in `specs/product/clubs/lifecycle.md` says.").replace(
            "Something else.", "Something else, `Case` in `specs/product/other.md`.").replace("- **THEN** y", "- **THEN** `Rule`") + self.ANOTHER % "More")
        out = self.faults("specs/product/other.md: a reference by title and path", "in line 9: `Club deletion` means requirement 'Club deletion' [REQ-000000000002]",
                          "in line 4: `Case` with the path specs/product/other.md: its target cannot be resolved: 2 requirements or scenarios", count=2)
        self.assertNotIn("`Rule`", out)
        self.assertIn("Hive's `upgrade` skill converts them", out)

    def test_damaged_ids(self):
        for bad in ("[REQ-00000000009]", "[SCN-000000000019]", "[000000000009]"):
            self.living(other=OTHER_SPEC.replace("[REQ-000000000009]", bad))
            self.faults("specs/product/other.md: the heading of requirement 'Rule' holds", bad)
            self.fits("validate", "a")

    def test_two_elements_with_the_same_id(self):
        self.living(other=OTHER_SPEC.replace("[REQ-000000000009]", "[REQ-000000000002]"))
        self.faults("'REQ-000000000002' is held by more than one element", "in specs/product/other.md", "in specs/" + CAP)

    def test_reference_to_nothing(self):
        self.living(other=OTHER_SPEC.replace("do x.", "do x [REQ-000000000077]."))
        self.faults("specs/product/other.md: statement of requirement 'Rule' [REQ-000000000009]", "'REQ-000000000077' leads to nothing")
        self.living(other=OTHER_SPEC.replace("do x.", "do x [REQ-000000000101]."))
        self.faults("leads to nothing", "ADDED requirement 'Club restoration' [DELTA-000000000101] of the pending change 'a' introduces it")

    ANOTHER = "\n### Requirement: %s [REQ-000000000011]\nIt SHALL x.\n\n#### Scenario: Case [SCN-000000000011]\n" + STEPS

    def test_name_that_exists_twice(self):
        self.living(other=OTHER_SPEC + self.ANOTHER % "Rule")
        self.faults("specs/product/other.md: requirement 'Rule' exists more than once")
        self.living(other=OTHER_SPEC + "\n#### Scenario: Case [SCN-000000000011]\n" + STEPS)
        self.faults("specs/product/other.md: requirement 'Rule': scenario 'Case' exists more than once")

    def test_same_name_elsewhere_is_no_fault(self):
        self.living(other=OTHER_SPEC + (self.ANOTHER % "Club deletion"))     # another specification, and another requirement for 'Case'
        self.fits("validate")

    def test_heading_that_is_out_of_place(self):
        self.living(other=OTHER_SPEC + "\n### Notes\nx\n")
        self.faults("specs/product/other.md: unexpected heading '### Notes' among the requirements")
        self.living(other=OTHER_SPEC + "\n#### Notes\nx\n")
        self.faults("specs/product/other.md: requirement 'Rule", "unexpected heading '#### Notes'")

    def test_further_section_and_code_block_are_not_out_of_place(self):
        for more in ("\n## Notes\n\n### More\nx\n", "\n```\n### Notes\n#### Notes\n```\n"):
            self.living(other=OTHER_SPEC + more)
            self.fits("validate")

    def test_pending_change_that_does_not_fit(self):
        self.change("b", new_spec(200, text="The system SHALL x [REQ-000000000077]."), cap="product/billing/fees.md")
        self.faults("changes/b/specs/product/billing/fees.md: ADDED requirement", "leads to nothing")

    def test_introduced_and_already_established(self):
        self.write("specs/product/moved.md", new_spec_file(200))
        self.faults("changes/b/specs/product/billing/fees.md: ", "'REQ-000000000200' is assigned to the requirement 'Fees rule' and is already established", "in specs/product/moved.md", count=3)

    def test_introduced_by_two_changes(self):
        self.change("b", new_spec(200).replace("SCN-000000000200", "SCN-000000000101"), cap="product/billing/fees.md")
        self.faults("'SCN-000000000101' is introduced more than once", "changes/a/", "changes/b/")

    def test_references_list_in_the_wrong_place(self):
        for old, new, place in (("- **THEN** y", "- **THEN** y\n\n**References:** [REQ-000000000001]", "scenario 'Case'"),
                                ("Something else.", "Something else.\n\n**References:**\n- [REQ-000000000001]", "the Purpose"),
                                ("do x.", "do x.\n\n**Rationale:** z\n\n**References:** [REQ-000000000001]", "rationale of requirement 'Rule'")):
            self.living(other=OTHER_SPEC.replace(old, new))
            self.faults("specs/product/other.md", place, "'**References:**' list stands in")


class RelatedChanges(Case):
    """Requirement: Related changes."""

    PURGE = new_spec(500, "Purge", "The system SHALL remove an `Active` club after a warning.").replace("- **THEN** y", "- **THEN** the club is deleted")

    def project(self):
        self.living()
        self.change("first", RESTORATION + "\n" + modified(restate(), op("#### ADDED Scenario: Owner tries to delete", 2, creates=ident("SCN", 5), body=STEPS)))
        self.change("second", ProjectedState.DEPENDENT, depends=["first"])
        self.change("purge", self.PURGE, cap="product/clubs/inactivity.md")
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
        self.assertRegex(out, r"quoting\n  specs/product/other\.md:\d+  ID REQ-000000000002  \| > As \[REQ-000000000002\] says\.")

    def test_delta_of_the_same_specification_is_listed_by_line_only_for_a_term(self):
        self.project()
        self.assertNotRegex(self.run_tool("related", "first")[1], r"specs/product/clubs/lifecycle\.md:\d+  ")
        self.assertRegex(self.run_tool("related", "first", "--term", "member")[1], r"specs/product/clubs/lifecycle\.md:\d+  term 'member'")

    def test_term_finds_a_change_for_another_specification(self):
        self.project()
        self.write("changes/purge/tasks.md", "# t\n")
        self.assertIn("purge", self.run_tool("related", "first")[1].split("NOT NAMED IN")[1])
        out = self.run_tool("related", "first", "--term", "DELET")[1]
        self.assertRegex(out.split("NOT NAMED IN")[0], r"purge\n  specs/product/clubs/inactivity\.md:\d+  term 'DELET'  \| - \*\*THEN\*\* the club is deleted")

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

    def test_a_reopened_line_counts_whatever_the_box_says_and_a_note_under_a_task_is_no_finding(self):
        """Scenario `Overview`: a reopened task is one with a `Reopened:` line, and a finding an entry under `Findings`."""
        self.living()
        self.change("c", RESTORATION)
        self.write("changes/c/tasks.md", """# t

## Tasks

- [x] 1. Both lines
  - Verify: test a
  - Reopened: 2026-12-12, by review
  - Evidence: ran on 2026-12-11, passed
- [x] 2. Verified again
  - Verify: test b
  - Evidence: ran on 2026-12-13, passed, after the review (`Reopened: 2026-12-12, by review`)
- [ ] 3. In the way
  - Verify: test c
  - Not done: test c needs a service that is not there

## Findings

## Open Questions

None
""")
        entry = json.loads(self.fits("status", "c", "--json"))["changes"][0]["files"]["tasks.md"]
        for what, found, wanted in (
                ("ticked, with both lines", "1. Both lines" in entry["tasks"]["reopened"], True),
                ("verified again, its evidence names the reopening", "2. Verified again" in entry["tasks"]["reopened"], False),
                ("a note under a task", entry["findings"], 0)):
            with self.subTest(what):
                self.assertEqual(found, wanted)
        self.assertEqual(entry, {"open_questions": "none", "findings": 0, "tasks": {
            "total": 3, "ticked": 2, "without_verify": [], "ticked_without_evidence": [], "reopened": ["1. Both lines"]}})
        self.assertIn("  tasks.md   Open Questions: None; 2 of 3 tasks ticked; 1 reopened\n", self.fits("status", "c"))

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
            self.assertIn("specs/product/other.md: 3 without an ID", out)

    def test_references_by_title_and_path_are_counted(self):
        self.living(other=OTHER_SPEC.replace("do x.", "do x as `Club deletion` in `specs/product/clubs/lifecycle.md` and `None` say, and `Club deletion`."))
        self.change("c", HEAD + modified(restate(after="It SHALL x as `Rule` in `specs/product/other.md` says, and `Case` in `specs/product/other.md`.")))
        out = self.fits("status")
        self.assertIn("  specs/product/other.md: 1\n  changes/c/specs/%s: 2\n" % CAP, out)
        self.assertIn("Hive's `upgrade` skill converts it", out)
        self.assertNotIn("line ", out)
        self.assertEqual(json.loads(self.fits("status", "--json"))["references_by_title_and_path"],
                         {"specs/product/other.md": {"references": 1, "resolved": 1}, "changes/c/specs/" + CAP: {"references": 2, "resolved": 2}})
        self.living()
        self.change("c", RESTORATION)
        self.assertNotIn("BY TITLE", self.fits("status"))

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
        self.change("other", new_spec(200), cap="product/clubs/other.md")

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


def found(case):
    """What the script finds in the project of a test: its references by title and path, and the places that may be references."""
    return hive.earlier_references(hive.Project(case.root))


class Earlier(Case):
    """A project whose texts name elements as they were named before elements had IDs."""

    def says(self, text, other=OTHER_SPEC, living=LIVING):
        """The statement of `Rule` in specs/product/other.md holds the text; what is found there."""
        self.living(living, other.replace("do x.", "do x: %s." % text))
        return self.lists()

    def lists(self):
        references, places = found(self)
        return [(r.text, r.path, r.target and r.target.id) for r in references], [(p.text, p.kind, [m.id for m in p.meant]) for p in places]

    def in_delta(self, *deltas, change="c", depends=()):
        for cap, text in zip((CAP, OTHER), deltas):
            if text:
                self.change(change, text, depends, cap)
        return self.lists()


class ReferenceByTitleAndPath(Earlier):
    """Requirement: Reference by title and path."""

    DELETION = "`Club deletion` in `specs/product/clubs/lifecycle.md`"

    def test_the_form(self):
        self.assertEqual(self.says("as " + self.DELETION), ([("Club deletion", CAP, REQ2)], []))
        self.assertEqual(self.says("`Owner deletes a club`, `specs/product/clubs/lifecycle.md`")[0], [("Owner deletes a club", CAP, SCN2)])
        self.assertEqual(self.says("`` Club deletion `` in `specs/product/clubs/lifecycle.md`")[0], [("Club deletion", CAP, REQ2)])
        self.assertEqual(self.says(self.DELETION + " [SPEC-000000000001]")[0], [("Club deletion", CAP, REQ2)])
        path = [("specs/product/clubs/lifecycle.md", "path", [SPEC1])]
        for text, places in ((self.DELETION.replace(" in", " [REQ-000000000002] in"), path), (self.DELETION.replace(" in", " [REQ-7] in"), path),
                             ("`Club deletion`, `x` and `specs/product/clubs/lifecycle.md`", path), ("`Club deletion`\nin `specs/product/clubs/lifecycle.md`", path),
                             ("`club deletion` in `specs/product/clubs/lifecycle.md`", path), ("Club deletion in `specs/product/clubs/lifecycle.md`", path),
                             ("`specs/product/clubs/lifecycle.md`, `Club deletion`", path), ("`Club deletion` in specs/product/clubs/lifecycle.md", []),
                             ("y\n\n##### " + self.DELETION, []), ("y\n\n```\n%s\n```\n" % self.DELETION, []), ("y\n\n    %s\n" % self.DELETION, [])):
            with self.subTest(text):
                self.assertEqual(self.says(text), ([], places))

    def test_the_form_in_a_starting_point(self):
        self.says(self.DELETION)
        before = "The system SHALL do x: %s.\n" % self.DELETION
        change = "# Other [SPEC-000000000009]\n\n" + modified(op("### Requirement: Rule", 1, ident("REQ", 9), before=before, after="It SHALL y."))
        self.write("specs/" + OTHER, OTHER_SPEC.replace("The system SHALL do x.\n", before))
        self.assertEqual([r.file for r in (self.in_delta(None, change), found(self)[0])[1]], ["specs/product/other.md"])
        self.fits()

    def test_column_and_line_are_those_of_the_file(self):
        self.living()
        for after in ("**After:** It SHALL x, `y`, as `Rule` in `specs/product/other.md` says.", "**After:**\n\nIt SHALL x, `y`, as `Rule` in `specs/product/other.md` says."):
            delta = HEAD + modified(restate(after="@")).replace("**After:**\n@", after)
            self.in_delta(delta)
            (r,), _ = found(self)
            line = delta.split("\n")[r.at]
            self.assertEqual((line[:r.column].endswith("as `Rule`"), line), (True, r.line))

    def test_target_in_a_pending_change(self):
        self.living()
        refers = "The system SHALL allow it, as `%s` in `specs/%s` says."
        added = RESTORATION.replace("The system SHALL allow an owner of a club to restore it from the archive.", refers % ("Club restoration", CAP))
        self.assertEqual(self.in_delta(added)[0], [("Club restoration", CAP, ident("REQ", 101))], "taken with the change carried out")
        renamed = HEAD + "## RENAMED Requirements\n\n" + op("### Requirement: Club deletion", 1, REQ2, before="Club deletion", after="Club removal")
        self.assertEqual(self.in_delta(renamed + modified(restate(2, after=refers % ("Club removal", CAP))))[0], [("Club removal", CAP, REQ2)])
        self.assertEqual(self.in_delta(renamed + modified(restate(2, after=refers % ("Club deletion", CAP))))[0], [], "the title is gone then")

    def test_reason_of_a_removal(self):
        self.living()
        removal = HEAD + References.REMOVAL % "as `Club deletion` in `specs/product/clubs/lifecycle.md` said, `Rule` in `specs/product/other.md` does."
        self.assertEqual(self.in_delta(removal)[0], [("Club deletion", CAP, REQ2), ("Rule", OTHER, ident("REQ", 9))])
        rename = "## RENAMED Requirements\n\n" + op("### Requirement: Club archiving", 2, REQ1, before="Club archiving", after="Archiving")
        for name in ("Club archiving", "Archiving"):
            both = HEAD + rename + References.REMOVAL % ("`%s` in `specs/product/clubs/lifecycle.md` does." % name)
            self.assertEqual(self.in_delta(both)[0], [(name, CAP, REQ1)], "before the change or with it carried out")

    def test_change_that_cannot_be_carried_out(self):
        self.living()
        added = "## ADDED Requirements\n\n### Requirement: New\nIt SHALL x, as `%s` in `specs/%s` says.\n\n#### Scenario: Newest\n" + STEPS
        rename = "\n## RENAMED Requirements\n\n### Requirement: Club archiving\n**After:** Archiving\n"
        self.assertEqual(self.in_delta(added % ("Club deletion", CAP))[0], [("Club deletion", CAP, REQ2)], "a draft")
        for delta, title, path, why in ((added + rename, "Club deletion", CAP, "renames or removes something in specs/" + CAP),
                                        (added, "New", CAP, "the draft that adds it is not completed"), (added, "Newest", CAP, "is not completed"),
                                        (added + "\n## Notes\n", "Club deletion", CAP, "cannot be read")):
            with self.subTest(why):
                self.assertEqual(self.in_delta(delta % (title, path))[0], [(title, path, None)])
                self.assertIn(why, found(self)[0][0].why)
        self.assertEqual(self.in_delta(added % ("Rule", OTHER) + rename)[0], [("Rule", OTHER, ident("REQ", 9))], "the rename is elsewhere")
        self.assertEqual(self.in_delta(added % ("Gone", CAP) + rename)[0], [], "no element of that title: no reference")
        stale = HEAD + modified(restate(before="Something older.", after="It SHALL x as `Club archiving` in `specs/product/clubs/lifecycle.md` says."))
        self.assertEqual(self.in_delta(stale)[0], [("Club archiving", CAP, REQ1)], "does not fit")
        self.in_delta(added % ("Club deletion", CAP), depends=["nowhere"])
        self.assertIn("there is no state that the change 'c' starts from", found(self)[0][0].why)

    def test_other_delta_of_the_change_in_the_earlier_format(self):
        self.living()
        added = "## ADDED Requirements\n\n### Requirement: New\nIt SHALL x, as `Club deletion` in `specs/product/clubs/lifecycle.md` says.\n\n#### Scenario: Newest\n" + STEPS
        self.in_delta(NotInThePresentFormat.EARLIER["'**To**:'"], added)
        (r,), _ = found(self)
        self.assertEqual((r.file, r.target), ("changes/c/specs/product/other.md", None))
        self.assertIn("cannot be read", r.why)

    def test_target_that_is_not_resolved(self):
        twice = LIVING.replace("#### Scenario: Owner deletes a club", "#### Scenario: Owner archives an active club")
        self.assertEqual(self.says("`Owner archives an active club` in `specs/product/clubs/lifecycle.md`", living=twice)[0], [("Owner archives an active club", CAP, None)])
        self.assertIn("2 requirements or scenarios", found(self)[0][0].why)
        for bad, why in (("[REQ-00000000002]", "damaged"), ("[SCN-000000000002]", "damaged"), ("[REQ-000000000001]", "held by more than one element")):
            self.assertEqual(self.says(self.DELETION, living=LIVING.replace("[REQ-000000000002]", bad))[0][0][2], None)
            self.assertIn(why, found(self)[0][0].why)
        self.says(self.DELETION, living=LIVING.replace(" [SPEC-000000000001]", "").replace(" [REQ-000000000002]", ""))
        self.assertIsNone(found(self)[0][0].why, "it gets its ID in the conversion")
        self.says(self.DELETION, living=without_ids(LIVING).split("\n", 1)[1])
        self.assertIn("has no title", found(self)[0][0].why)

    def test_path_that_names_no_specification(self):
        for path in ("specs/product/clubs/none.md", "clubs/lifecycle.md", "docs/clubs/lifecycle.md", "specs/product/clubs", "specs/product/clubs/lifecycle.md#club-deletion"):
            self.assertEqual(self.says("`Club deletion` in `%s`" % path), ([], []))

    def test_inline_code_that_is_no_title(self):
        self.assertEqual(self.says("what the `specify` skill does beyond `specs/product/clubs/lifecycle.md`"), ([], [("specs/product/clubs/lifecycle.md", "path", [SPEC1])]))
        self.fits("validate")


class PlacesThatMayBeReferences(Earlier):
    """Scenario: Places that may be references; Specification of a staged migration unit."""

    def test_what_is_listed(self):
        self.assertEqual(self.says("`Case`, `Rule` and `specs/product/clubs/lifecycle.md`"), ([], [
            ("Case", "title", [ident("SCN", 9)]), ("Rule", "title", [ident("REQ", 9)]), ("specs/product/clubs/lifecycle.md", "path", [SPEC1])]))
        places = found(self)[1]
        self.assertEqual({(p.file, p.at) for p in places}, {("specs/product/other.md", 8)})
        self.assertEqual(len({p.key for p in places}), 3)
        self.assertEqual(self.says("`Rule` [REQ-000000000009] and `specs/product/other.md` [SPEC-000000000009]"), ([], []))
        self.assertEqual(self.says("`Other`"), ([], []), "the title of the specification is no requirement or scenario")
        self.assertEqual(self.says("y\n\n##### `Rule`\n```\n`Rule`\n```"), ([], []))

    def test_title_that_only_another_specification_holds(self):
        self.assertEqual(self.says("`Club deletion`"), ([], []))

    def test_title_with_more_than_one_meaning(self):
        self.assertEqual(self.says("`Case`", OTHER_SPEC + WholeCollection.ANOTHER % "More")[1], [("Case", "title", [ident("SCN", 9), ident("SCN", 11)])])

    def test_reference_by_title_and_path_is_none(self):
        self.assertEqual(self.says("`Rule` in `specs/product/other.md`"), ([("Rule", OTHER, ident("REQ", 9))], []))

    def test_in_a_pending_change(self):
        self.living()
        self.assertEqual(self.in_delta(HEAD + modified(restate(before="`Rule`", after="It SHALL x, `Club archiving`, `Rule`, `x`, `specs/product/other.md`.")))[1],
                         [("Club archiving", "title", [REQ1]), ("specs/product/other.md", "path", [ident("SPEC", 9)])])

    def test_no_other_command_lists_them(self):
        self.says("`Case` and `specs/product/clubs/lifecycle.md`")
        for command in (("status",), ("validate",)):
            self.assertNotIn("`Case`", self.fits(*command))


class StagedUnitInAnEarlierFormat(Case):
    """Scenario: Specification of a staged migration unit."""

    def test_neither_list_holds_it_and_it_is_named_apart(self):
        self.living()
        text = "The system SHALL x as `Rule` in `specs/product/other.md` and `Case` say."
        for written in (True, False):       # as staged, and changed by hand since
            self.write("changes/%s/specs/product/u/a.md" % UNIT, new_spec(600, "Part", text))
            self.write("specs/product/u/a.md", new_spec_file(600, "Part", text) + ("" if written else "\n#### Scenario: By hand\n" + STEPS))
            self.assertEqual(found(self)[1], [])
            out = self.fits("upgrade")
            self.assertIn("Nothing can be converted now, and the project is not up to date", out)
            self.assertIn("specs/product/u/a.md: %s1 reference(s) by title and path. It belongs to the migration unit staged in changes/%s/" % (
                "" if written else "1 without an ID, ", UNIT), out)
            self.assertNotIn("assign --living", out)
        self.assertIn("specs/product/u/a.md: 1 without an ID", self.fits("status"))
        self.assertIn("specs/product/u/a.md: 1\n", self.fits("status"))
        self.refuses("validate", says="specs/product/u/a.md: a reference by title and path")
        shutil.rmtree(os.path.join(self.root, "changes", UNIT))
        self.assertIn("CAN BE CONVERTED\n  specs/product/u/a.md: 1 without an ID", self.fits("upgrade"))
        self.assertEqual([p.text for p in found(self)[1]], ["Case"])


class WhatIsInAnEarlierFormat(Earlier):
    """Requirement: What of a project is in an earlier format. No call changes a file."""

    UP_TO_DATE = "Nothing is to be converted: no specification and no delta is in an earlier format."
    NOT_NOW = "Nothing can be converted now, and the project is not up to date"

    def test_what_can_be_converted(self):
        self.living(other=OTHER_SPEC.replace(" [SCN-000000000009]", ""))
        self.change("c", "## ADDED Requirements\n\n### Requirement: New\nIt SHALL x, as `Club deletion` in `specs/product/clubs/lifecycle.md` says.\n\n#### Scenario: N\n" + STEPS)
        self.change("e", NotInThePresentFormat.EARLIER["'**To**:'"])
        out = self.fits("upgrade")
        can, left = out.split("\nIN AN EARLIER FORMAT, AND NOT CONVERTED NOW\n")
        self.assertIn("specs/product/other.md: 1 without an ID", can)
        self.assertIn("changes/c/specs/%s, line 4: `Club deletion` means requirement 'Club deletion' [REQ-000000000002]" % CAP, can)
        self.assertNotIn("changes/e/", can)
        self.assertIn("changes/e/: written in the earlier format: specs/%s." % CAP, left)
        self.assertIn("`specify`", left)

    def test_nothing_to_convert(self):
        self.living()
        self.change("c", RESTORATION)
        self.assertIn(self.UP_TO_DATE, self.fits("upgrade"))

    def test_only_what_cannot_be_converted_now(self):
        damaged = LIVING.replace("[REQ-000000000002]", "[REQ-00000000002]")
        self.says("`Club deletion` in `specs/product/clubs/lifecycle.md`", living=damaged)
        out = self.fits("upgrade")
        self.assertIn("specs/product/other.md, line 9: `Club deletion` with the path specs/product/clubs/lifecycle.md: its target cannot be resolved: its ID is damaged", out)
        self.living()
        self.change("e", NotInThePresentFormat.EARLIER["'**To**:'"])
        for text in (out, self.fits("upgrade")):
            self.assertIn(self.NOT_NOW, text)
            self.assertNotIn(self.UP_TO_DATE, text)
            self.assertNotIn("CAN BE CONVERTED", text)

    def test_what_is_no_sign_of_an_earlier_format(self):
        self.says("`Case` and `specs/product/clubs/lifecycle.md`", OTHER_SPEC.replace("[REQ-000000000009]", "[REQ-00000000009]"))
        self.change("c", DRAFT)
        self.assertIn(self.UP_TO_DATE, self.fits("upgrade"))
        self.write("specs/product/notes.md", "## Something\n\nNo title.\n")
        out = self.fits("upgrade")
        self.assertIn(self.UP_TO_DATE, out)
        self.assertIn("IN A FORM THAT IS NOT RECOGNIZED\n  specs/product/notes.md: it has no title", out)


class Converting(Earlier):
    """A project in an earlier format, and a request file outside it."""

    LACKING = LIVING.replace(" [REQ-000000000002]", "").replace(" [SCN-000000000002]", "")
    REFERS = OTHER_SPEC.replace("do x.", "do x, as `Club deletion` in `specs/product/clubs/lifecycle.md` says, `Case`, `Rule`.")

    def setUp(self):
        super().setUp()
        outside = tempfile.TemporaryDirectory()
        self.addCleanup(outside.cleanup)
        self.request = os.path.join(outside.name, "request.json")

    def earlier(self, *changes):
        """Two headings without an ID, a reference by title and path to one of them, and two places."""
        self.living(self.LACKING, self.REFERS)
        for name, delta, cap in changes:
            self.change(name, delta, cap=cap)

    def prepare(self, code=0, says=()):
        before = self.tree()
        status, out = self.run_tool("upgrade", "--prepare", self.request)
        self.assertEqual(status, code, out)
        for text in [says] if isinstance(says, str) else says:
            self.assertIn(text, out)
        self.assertEqual(self.tree(), before, "--prepare changed a file of the project")
        m = re.search(r"^Fingerprint: (\w+)$", out, re.M)
        return m and m.group(1), out

    @property
    def data(self):
        with open(self.request, encoding="utf-8") as f:
            return json.load(f)

    def edit(self, act):
        data = self.data
        act(data)
        with open(self.request, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def answer(self, *yes):
        """These words get the first element listed, everything else stays as it is written."""
        def act(data):
            for p in data["places"]:
                p["answer"] = next(iter(p["elements"])) if p["words"] in yes else hive.LEAVE
        self.edit(act)

    def prepared(self, *yes, says=()):
        """Prepared with these words settled. Returns the fingerprint and what was printed."""
        self.prepare()
        self.answer(*yes)
        fingerprint, out = self.prepare(says=says)
        self.assertTrue(fingerprint, out)
        return fingerprint, out

    def upgrade(self, *yes, says=()):
        """The whole conversion. Returns what the write printed."""
        status, out = self.run_tool("upgrade", "--write", self.request, "--prepared", self.prepared(*yes, says=says)[0])
        self.assertEqual(status, 0, out)
        return out

    def drawn(self, words):
        return next(h["id"] for h in self.data["headings"] if h["heading"].endswith(words))

    def not_written(self, fingerprint, *says):
        return self.refuses("upgrade", "--write", self.request, "--prepared", fingerprint, says=says)


RULE = "# Other [SPEC-000000000009]\n\n" + modified("%s")
RULE_BEFORE = Converting.REFERS.split("Rule [REQ-000000000009]\n")[1].split("\n")[0]


class ConversionOfAnEarlierFormat(Converting):
    """Requirement: Conversion of an earlier format."""

    # ---- what is prepared

    def test_prepared_again_gives_the_same(self):
        self.earlier()
        first, out = self.prepare(says=("PLACES WITHOUT AN ANSWER: 2 OF 2", "specs/product/other.md:9:"))
        self.assertIsNone(first)
        ids = [h["id"] for h in self.data["headings"]]
        self.assertEqual([i[:4] for i in ids], ["REQ-", "SCN-"])
        self.answer("Case")
        (a, _), (b, out) = self.prepare(), self.prepare()
        self.assertTrue(a)
        self.assertEqual((a, ids), (b, [h["id"] for h in self.data["headings"]]))
        self.assertIn("what is put into them are the same as in the last preparation", out)
        self.assertIn("| The system SHALL do x, as `Club deletion` in", out)
        self.assertIn("gets behind `Case` the ID of scenario 'Case' [SCN-000000000009] of 'Rule' in specs/product/other.md", out)
        self.assertIn("1 place(s) stay as they are written", out)

    def test_every_file_that_is_read_is_part_of_the_fingerprint(self):
        self.earlier(("c", RESTORATION, CAP))
        self.write("changes/.old.hive-migrate/specs/product/u/a.md", new_spec(600))
        seen = [self.prepared()[0]]
        for path, text in (("specs/product/other.md", self.REFERS + "\n"), ("specs/product/more.md", new_spec_file(700)), ("changes/c/idea.md", idea() + "\n"),
                           ("changes/c/specs/" + CAP, RESTORATION + "\n"), ("changes/.old.hive-migrate/specs/product/u/a.md", new_spec(601))):
            self.write(path, text)
            fingerprint, out = self.prepare(says="CHANGED SINCE THE REQUEST FILE WAS WRITTEN\n  " + path)
            self.assertNotIn(fingerprint, seen + [None], path)
            seen.append(fingerprint)

    def test_line_endings_and_byte_order_mark(self):
        self.earlier()
        raw = ("\ufeff" + self.REFERS.replace("\n", "\r\n") + "\r\n\r\n").encode()
        self.write("specs/product/other.md", raw)
        self.upgrade("Rule")
        ident_ = re.search(r"Club deletion \[(REQ-\w+)\]", self.read("specs/" + CAP)).group(1)
        with open(os.path.join(self.root, "specs", "product", "other.md"), "rb") as f:
            self.assertEqual(f.read(), raw.replace(b"`Club deletion`", b"`Club deletion` [%s]" % ident_.encode())
                             .replace(b"`Rule`", b"`Rule` [REQ-000000000009]"))

    def test_reference_of_a_delta_to_an_element_that_gets_its_id_now(self):
        delta = RESTORATION.replace("from the archive.", "as `Club deletion` in `specs/product/clubs/lifecycle.md` says.")
        self.earlier(("c", delta, CAP))
        out = self.upgrade()
        self.assertIn("`Club deletion` [%s] in" % re.search(r"Club deletion \[(REQ-\w+)\]", self.read("specs/" + CAP)).group(1),
                      self.read("changes/c/specs/" + CAP))
        self.assertIn("changes/c/specs/" + CAP, out)
        self.fits("validate")

    # ---- starting points

    def test_starting_point_follows(self):
        change = op("### Requirement: Rule", 1, ident("REQ", 9), before=RULE_BEFORE, after="It SHALL y.")
        on_the_label = change.replace("**Before:**\n> ", "**Before:** ")
        self.assertNotEqual(change, on_the_label)
        for text in (change, on_the_label):
            self.earlier(("c", RULE % text, OTHER))
            out = self.upgrade("Case", says="changes/c/specs/product/other.md: 2 in a Before")
            now = self.read("specs/product/other.md").split("Rule [REQ-000000000009]\n")[1].split("\n")[0]
            self.assertEqual(self.read("changes/c/specs/product/other.md"), RULE % text.replace(RULE_BEFORE, now))
            self.assertIn("in the Before of MODIFIED requirement 'Rule' [DELTA-000000000001]", out)
            self.fits("validate")

    def test_starting_point_that_quotes_a_heading_that_gets_its_id(self):
        body = OTHER_SPEC.split("Rule [REQ-000000000009]\n")[1].replace(" [SCN-000000000009]", "")
        more = "\n### Requirement: More [REQ-000000000011]\nIt SHALL x.\n\n#### Scenario: M [SCN-000000000011]\n" + STEPS
        self.living(other=OTHER_SPEC.replace(" [SCN-000000000009]", "") + more)
        self.change("c", "# Other [SPEC-000000000009]\n\n## REMOVED Requirements\n\n" + op(
            "### Requirement: Rule", 1, ident("REQ", 9), before=body, reason="gone"), cap=OTHER)
        self.refuses("validate", "c", says="lack IDs")
        self.prepare(says="c: could not be judged before, and fits")
        self.upgrade()
        self.assertRegex(self.read("changes/c/specs/product/other.md"), r"> #### Scenario: Case \[SCN-\w{12}\]\n")
        self.fits("validate")

    def test_starting_point_that_did_not_match_stays(self):
        self.earlier(("c", RULE % op("### Requirement: Rule", 1, ident("REQ", 9), before="Older, as `Club deletion` in `specs/product/clubs/lifecycle.md`.",
                                     after="It SHALL y."), OTHER))
        before = self.read("changes/c/specs/product/other.md")
        out = self.upgrade(says="does not fit. What is said here can have been so before: the cause is not established")
        self.assertEqual(self.read("changes/c/specs/product/other.md"), before)
        self.assertNotIn("changes/c", out)

    def test_starting_point_that_held_the_id_already(self):
        held = "The system SHALL do x, as `Club deletion` [REQ-000000000002] in `specs/product/clubs/lifecycle.md` says, `Case`, `Rule`."
        self.living(other=self.REFERS)
        self.change("c", RULE % op("### Requirement: Rule", 1, ident("REQ", 9), before=held, after="It SHALL y."), cap=OTHER)
        self.refuses("validate", "c", says="is not what is there now")
        before = self.read("changes/c/specs/product/other.md")
        self.upgrade(says=("THE ONLY DIFFERENCE WAS AN ID THEIR Before HELD ALREADY\n  changes/c/specs/product/other.md: MODIFIED requirement 'Rule' [DELTA-000000000001]",
                           "c: did not fit before, and fits"))
        self.assertEqual(self.read("changes/c/specs/product/other.md"), before)
        self.fits("validate")

    def test_starting_point_with_a_prerequisite(self):
        """The second change quotes what the first writes, and the first quotes what is converted."""
        after = "The system SHALL y, as `Club deletion` in `specs/product/clubs/lifecycle.md` says."
        self.earlier(("a", RULE % op("### Requirement: Rule", 1, ident("REQ", 9), before=RULE_BEFORE, after=after), OTHER))
        self.change("b", RULE % op("### Requirement: Rule", 2, ident("REQ", 9), before=after, after="It SHALL z."), ["a"], OTHER)
        self.upgrade("Rule", says="a, b: could not be judged before, and fits")
        ident_ = re.search(r"Club deletion \[(REQ-\w+)\]", self.read("specs/" + CAP)).group(1)
        self.assertIn("> " + after.replace("deletion`", "deletion` [%s]" % ident_), self.read("changes/b/specs/product/other.md"))
        self.fits("validate")

    def test_problem_that_becomes_visible(self):
        self.living(other=self.REFERS)
        self.change("c", HEAD + References.REMOVAL % "gone")
        self.fits("validate", "c")
        self.upgrade(says=("c: is judged differently", "still refers to it", "the conversion made this visible"))
        self.assertIn("`Club deletion` [REQ-000000000002] in", self.read("specs/product/other.md"))
        self.refuses("validate", "c", says="specs/product/other.md still refers to it")

    def test_change_that_is_not_judged(self):
        self.earlier(("draft", DRAFT, CAP), ("old", NotInThePresentFormat.EARLIER["'**To**:'"], CAP))
        _, out = self.prepared(says="draft, old: holds a draft that is not completed, or a delta in the earlier format, and is not judged\n")
        self.assertNotIn("the cause is not established", out)

    # ---- the verification can fail: each of its checks with the step it guards done wrong

    def fault(self, target, name, wrong, *says):
        self.earlier(("c", RULE % op("### Requirement: Rule", 1, ident("REQ", 9), before=RULE_BEFORE, after="It SHALL y."), OTHER))
        self.prepare()
        self.answer("Case", "Rule")
        self.assertTrue(self.prepare()[0], "without the fault it is prepared")
        with patch.object(target, name, wrong):
            fingerprint, out = self.prepare(code=1, says=("Not prepared.",) + says)
        self.assertIsNone(fingerprint)
        self.assertNotIn("Fingerprint", out)

    def test_fault_content_that_changes(self):
        real = hive.put_in
        self.fault(hive, "put_in", lambda text, puts: real(text, puts).replace("- **WHEN** x", "- **WHEN**  x"),
                   "specs/product/other.md: without what is added it is not the file that was read")

    def test_fault_wrong_column(self):
        real = hive.put_in
        self.fault(hive, "put_in", lambda text, puts: real(text, [p._replace(column=p.column - 1) if p.why == "place" else p for p in puts]),
                   "specs/product/other.md: without what is added", "`Case` does not refer to scenario 'Case'")

    def test_fault_heading_left_out(self):
        real = hive.Conversion.headings

        def wrong(work):
            real(work)
            work.puts.pop()
        self.fault(hive.Conversion, "headings", wrong, "the heading does not hold the ID it was to get", "would still lack IDs")

    def test_fault_reference_left_out(self):
        def wrong(work):
            pass
        self.fault(hive.Conversion, "references", wrong, "`Club deletion` does not refer to requirement 'Club deletion'",
                   "5 additions were to be made, and 4 would be", "would still be a reference by title and path")

    def test_fault_place_left_out(self):
        real = hive.Conversion.places

        def wrong(work):
            real(work)
            work.puts.pop()
        self.fault(hive.Conversion, "places", wrong, "`Rule` does not refer to requirement 'Rule'", "5 additions were to be made, and 4 would be")

    def test_fault_starting_point_left_out(self):
        self.fault(hive.Conversion, "of_before", staticmethod(lambda *_: []),
                   "the Before of MODIFIED requirement 'Rule' [DELTA-000000000001] matched, and would no longer match")

    def test_fault_scenario_of_another_requirement(self):
        """Two requirements have a scenario of the same name: the title of the element is right, and the element is not."""
        self.living(self.LACKING, OTHER_SPEC.replace("do x.", "do `Case`.") + WholeCollection.ANOTHER % "More")
        self.prepare()
        self.edit(lambda d: d["places"][0].update(answer=ident("SCN", 9)))
        self.assertTrue(self.prepare()[0])
        real = hive.Conversion.places

        def wrong(work):
            real(work)
            work.puts[-1] = work.puts[-1]._replace(id=ident("SCN", 11))
        with patch.object(hive.Conversion, "places", wrong):
            self.prepare(code=1, says="`Case` does not refer to scenario 'Case' [SCN-000000000009] of 'Rule'")

    # ---- the answers

    def test_places_are_answered_apart(self):
        self.earlier()
        self.write("specs/product/other.md", self.REFERS.replace("`Case`, `Rule`", "`Case`, `Case`, `Rule`"))
        self.prepare()
        self.edit(lambda d: [p.update(answer=a) for p, a in zip(d["places"], (hive.LEAVE, ident("SCN", 9), hive.LEAVE))])
        fingerprint, _ = self.prepare()
        self.assertEqual(self.run_tool("upgrade", "--write", self.request, "--prepared", fingerprint)[0], 0)
        self.assertIn("`Case`, `Case` [SCN-000000000009], `Rule`.", self.read("specs/product/other.md"))

    def test_path_answered_with_its_specification(self):
        self.earlier()
        self.write("specs/product/other.md", self.REFERS.replace("Something else.", "More than `specs/product/clubs/lifecycle.md` says."))
        self.upgrade("specs/product/clubs/lifecycle.md")
        self.assertIn("More than `specs/product/clubs/lifecycle.md` [SPEC-000000000001] says.", self.read("specs/product/other.md"))

    def test_six_places_give_six_additions(self):
        self.earlier()
        self.write("specs/product/other.md", self.REFERS.replace("`Case`, `Rule`", "`Case`, " * 6 + "`Rule`"))
        self.upgrade("Case")
        self.assertEqual(self.read("specs/product/other.md").count("`Case` [SCN-000000000009]"), 6)

    def test_every_place_is_accounted_for_once(self):
        self.earlier()
        self.prepare()
        self.answer("Case")
        sound = self.data
        case, rule = [p["place"] for p in sound["places"]]
        fingerprint, _ = self.prepare()
        for act, says in ((lambda p: p.pop(), rule + " has no entry"), (lambda p: p.append(dict(p[0])), case + " is in the request file more than once"),
                          (lambda p: p.append(dict(p[0], place="specs/product/other.md:1:1")), "specs/product/other.md:1:1 is in the request file, and the files hold no such place"),
                          (lambda p: p[0].update(answer=REQ1), "%s: the answer '%s' is none of the elements" % (case, REQ1)),
                          (lambda p: p[0].update(answer=["x"]), case + ": the answer")):
            with self.subTest(says):
                self.edit(lambda d: (d.clear(), d.update(json.loads(json.dumps(sound))), act(d["places"])))
                self.prepare(code=1, says=("Not prepared.", says))
                self.not_written(fingerprint, says)
        self.edit(lambda d: (d.clear(), d.update(json.loads(json.dumps(sound))), d["places"][1].update(answer=None)))
        self.not_written(fingerprint, rule + " has no answer")
        self.assertIsNone(self.prepare(says=("PLACES WITHOUT AN ANSWER: 1 OF 2", rule))[0])

    def test_place_whose_only_element_cannot_be_used(self):
        self.living(self.LACKING, OTHER_SPEC.replace("do x.", "do `Case`.").replace("[SCN-000000000009]", "[SCN-00000000009]"))
        self.assertTrue(self.prepare(says="1 place(s) stay as they are written")[0])
        self.assertEqual((self.data["places"][0]["answer"], self.data["places"][0]["no element"]), (hive.LEAVE, "its ID is damaged"))

    def test_answers_are_kept_where_the_line_did_not_change(self):
        self.earlier()
        self.write("specs/product/other.md", self.REFERS.replace("- **THEN** y", "- **THEN** `Rule` holds"))
        fingerprint, _ = self.prepared("Case", "Rule")
        same = "what is put into them are the same as in the last preparation"
        self.write("specs/product/other.md", self.read("specs/product/other.md").replace("Something else.", "Something else.\n\nAnd more."))      # moves the lines
        self.not_written(fingerprint, "no longer what the conversion was prepared from", "specs/product/other.md changed")
        second, _ = self.prepare(says=same)
        self.assertNotEqual(second, fingerprint)
        self.write("specs/product/other.md", self.read("specs/product/other.md").replace("`Rule` holds", "`Rule` still holds"))
        self.prepare(says=("PLACES WITHOUT AN ANSWER: 1 OF 3\n  specs/product/other.md:15:",))
        self.assertEqual([p["answer"] for p in self.data["places"]], [ident("SCN", 9), ident("REQ", 9), None])
        self.edit(lambda d: d["places"][2].update(answer=hive.LEAVE))
        self.prepare(says="what is put into them are NOT the same as")

    # ---- the write

    def test_written_as_a_whole_and_nothing_else(self):
        draft = "## ADDED Requirements\n\n### Requirement: New\nIt SHALL x, as `Club deletion` in `specs/product/clubs/lifecycle.md` says.\n\n#### Scenario: N\n" + STEPS
        self.earlier(("draft", draft, CAP), ("old", NotInThePresentFormat.EARLIER["'**To**:'"], CAP))
        for name in ("design.md", "tasks.md"):
            self.write("changes/draft/" + name, "As `Club deletion` in `specs/product/clubs/lifecycle.md` says.\n")
        self.write("changes/%s/specs/product/u/a.md" % UNIT, new_spec(600, "Part", "It SHALL x, `Rule` in `specs/product/other.md`."))
        self.write("specs/product/u/a.md", new_spec_file(600, "Part", "It SHALL x, `Rule` in `specs/product/other.md`.") + "\n#### Scenario: By hand\n" + STEPS)
        before = {path: self.read(path) for path in self.tree()}
        out = self.upgrade("Case")
        new = re.findall(r"^  line \d+: (?:requirement|scenario) '.*' ((?:REQ|SCN)-\w{12})$", out, re.M)
        self.assertEqual(len(new), 2, out)
        after = {path: self.read(path) for path in self.tree()}
        changed = {path for path in after if after[path] != before.get(path)}
        self.assertEqual((set(after), changed), (set(before), {"specs/" + CAP, "specs/product/other.md", "changes/draft/specs/" + CAP}))
        self.assertEqual(after["specs/product/other.md"].count("`Case` [SCN-000000000009]"), 1)
        self.assertEqual(after["changes/draft/specs/" + CAP], draft.replace("`Club deletion`", "`Club deletion` [%s]" % new[0]), "the draft stays one")
        for path in changed:
            text = after[path].replace("`Case` [SCN-000000000009]", "`Case`")
            for ident_ in new:
                text = text.replace(" [%s]" % ident_, "")
            self.assertEqual(text, before[path])
        for text in ("scenario 'Owner deletes a club' " + new[1], "`Case` refers to scenario 'Case' [SCN-000000000009] of 'Rule' in specs/product/other.md, settled by reading",
                     "changes/draft/specs/" + CAP, "The project is not up to date", "changes/old/: written in the earlier format: specs/" + CAP, "specs/product/u/a.md: 1 without an ID", "Nothing was committed"):
            self.assertIn(text, out)
        self.assertFalse(os.path.exists(self.request), "the request file is removed")
        self.assertIn("Nothing can be converted now", self.fits("upgrade"))

    def test_run_again_changes_nothing(self):
        self.earlier(("c", DRAFT, "product/new.md"))
        self.upgrade("Rule")
        self.assertIn(WhatIsInAnEarlierFormat.UP_TO_DATE, self.fits("upgrade"))
        for command in (("--prepare", self.request), ("--write", self.request, "--prepared", "x")):
            self.assertIn(WhatIsInAnEarlierFormat.UP_TO_DATE, self.fits("upgrade", *command))
        self.assertFalse(os.path.exists(self.request))
        self.assertNotIn("by title and path", self.run_tool("validate")[1])

    # ---- a reference that is resolved only with what the conversion puts in

    HELD = RULE_BEFORE.replace("deletion`", "deletion` [REQ-000000000002]")
    SAYS = "It SHALL y, as `%s` in `specs/product/clubs/lifecycle.md` says."
    RENAMING = HEAD + "## RENAMED Requirements\n\n" + op("### Requirement: Club archiving", 7, REQ1, before="Club archiving", after="Archiving")

    def rule(self, change, n, before, after, renames=True, depends=()):
        """A change of `Rule` that, by its Before, fits only when the ID is put into specs/product/other.md."""
        self.change(change, RULE % op("### Requirement: Rule", n, ident("REQ", 9), before=before, after=after), depends, OTHER)
        if renames:
            self.write("changes/%s/specs/%s" % (change, CAP), self.RENAMING)

    def once(self, *yes, puts, passes):
        """One preparation, one write, and nothing for the next invocation. Returns what the preparation printed."""
        before, real, seen = {path: self.read(path) for path in self.tree()}, hive.Conversion.newly_resolved, []

        def counted(work):
            seen.append(real(work))
            return seen[-1]
        with patch.object(hive.Conversion, "newly_resolved", counted):
            fingerprint, out = self.prepared(*yes)
        self.assertEqual(seen, [True] * passes + [False], "every pass but the last takes in at least one more")
        self.assertNotIn("cannot be resolved", out)
        answers = [(p["place"], p["answer"]) for p in self.data["places"]]
        self.assertEqual(self.prepare(says="are the same as in the last preparation")[0], fingerprint)
        self.assertEqual([(p["place"], p["answer"]) for p in self.data["places"]], answers, "what was answered stays")
        status, written = self.run_tool("upgrade", "--write", self.request, "--prepared", fingerprint)
        self.assertEqual(status, 0, written)
        self.assertIn("%d ID(s) put into" % puts, written)
        self.assertNotIn("The project is not up to date", written)
        after = {path: self.read(path) for path in self.tree()}
        self.assertEqual({path: re.sub(r" \[(REQ|SCN|SPEC)-\w{12}\]", "", text) for path, text in after.items()},
                         {path: re.sub(r" \[(REQ|SCN|SPEC)-\w{12}\]", "", text) for path, text in before.items()}, "only IDs are added")
        for command in ((), ("--prepare", self.request), ("--write", self.request, "--prepared", fingerprint)):
            again = self.fits("upgrade", *command)
            self.assertIn(WhatIsInAnEarlierFormat.UP_TO_DATE, again)
            self.assertNotIn("PLACES", again)
        self.assertFalse(os.path.exists(self.request), "no place is listed for anybody to read")
        self.assertEqual({path: self.read(path) for path in self.tree()}, after)
        self.fits("validate")
        return out

    def test_reference_in_a_change_that_fits_through_the_conversion(self):
        self.living(other=self.REFERS)
        self.rule("c", 1, self.HELD, self.SAYS % "Club deletion")
        self.assertIn("its target cannot be resolved", self.fits("upgrade"), "before the conversion")
        out = self.once(puts=2, passes=1)
        self.assertIn("changes/c/specs/product/other.md: 1 at references by title and path", out)
        self.assertIn(self.SAYS.replace("%s`", "Club deletion` [REQ-000000000002]"), self.read("changes/c/specs/product/other.md"))

    def test_reference_in_a_change_that_builds_on_such_a_change(self):
        self.living(other=self.REFERS)
        self.rule("a", 1, self.HELD, "It SHALL y.", renames=False)
        self.rule("b", 2, "It SHALL y.", self.SAYS % "Club deletion", renames=False, depends=["a"])
        self.once(puts=2, passes=1)

    def test_each_change_makes_the_next_one_fit(self):
        """The second quotes what the first writes, with the ID the first gets only in the first further pass."""
        self.living(other=self.REFERS)
        self.rule("a", 1, self.HELD, self.SAYS % "Club deletion")
        self.rule("b", 2, (self.SAYS % "Club deletion").replace("deletion`", "deletion` [REQ-000000000002]"),
                  self.SAYS % "Owner archives an active club", renames=False, depends=["a"])
        self.write("changes/b/specs/" + CAP, HEAD + "## RENAMED Requirements\n\n" + op(
            "### Requirement: Club deletion", 8, REQ2, before="Club deletion", after="Deletion"))
        self.once(puts=3, passes=2)

    def test_what_was_answered_stays_beside_such_a_reference(self):
        """Places before and behind the reference in the same line, and a title that only the change that then fits gives."""
        self.living(other=self.REFERS)
        self.rule("c", 1, self.HELD.replace("`Case`", "`Case` [SCN-000000000009]"),
                  "It SHALL y, `Case`, `Case`, `Case`, as `Archiving` in `specs/product/clubs/lifecycle.md`, `Case`.")
        self.once("Case", puts=7, passes=1)
        case = "`Case` [SCN-000000000009]"
        self.assertIn("It SHALL y, %s, %s, %s, as `Archiving` [REQ-000000000001] in `specs/product/clubs/lifecycle.md`, %s." % (case, case, case, case),
                      self.read("changes/c/specs/product/other.md"))

    ARCHIVING = "\n#### Scenario: Archiving [SCN-000000000008]\n" + STEPS

    def title_of_two(self):
        """`Archiving` names a scenario of its own specification, and with the change carried out a requirement at the path."""
        self.living(other=self.REFERS + self.ARCHIVING)
        self.rule("c", 1, self.HELD, self.SAYS % "Archiving")
        return "changes/c/specs/product/other.md:12:27"

    def set(self, place, answer):
        self.edit(lambda d: next(p for p in d["places"] if p["place"] == place).update(answer=answer))

    def test_title_settled_as_the_element_of_its_own_specification(self):
        self.title_of_two()
        self.once("Archiving", puts=2, passes=0)
        self.assertIn((self.SAYS % "Archiving").replace("g`", "g` [SCN-000000000008]"), self.read("changes/c/specs/product/other.md"))

    def test_decision_to_leave_a_title_is_not_overridden(self):
        """It is said before anything is written, and as long as the decision stands nothing is written, at no run."""
        place = self.title_of_two()
        self.prepare()
        self.answer()
        entry = next(p for p in self.data["places"] if p["place"] == place)
        self.assertEqual((list(entry["elements"]), entry["answer"]), ([ident("SCN", 8)], hive.LEAVE), "somebody chose")
        says = (place + ": the answer for `Archiving` is 'leave as written'", "a reference to requirement 'Archiving' [REQ-000000000001]",
                "Ask the user", "the answer is REQ-000000000001")
        for _ in range(2):
            self.assertIsNone(self.prepare(code=1, says=("Not prepared. No file of the project was changed. 1 problem(s)",) + says)[0])
            self.assertEqual(next(p for p in self.data["places"] if p["place"] == place)["answer"], hive.LEAVE, "the answer stays")
        self.not_written("0" * 20, *says)

    def test_decision_to_leave_a_title_that_the_user_changes(self):
        """The new answer is shown as the single place it is, and the next invocation finds nothing."""
        place, real = self.title_of_two(), self.answer
        self.prepare()

        def answer(*yes):
            real(*yes)
            self.set(place, REQ1)
        with patch.object(self, "answer", answer):
            out = self.once(puts=2, passes=1)
        self.assertIn("PLACES SETTLED BY READING\n  %s\n    | %s\n    gets behind `Archiving` the ID of requirement 'Archiving' [REQ-000000000001]"
                      % (place, self.SAYS % "Archiving"), out)
        self.assertIn((self.SAYS % "Archiving").replace("g`", "g` [REQ-000000000001]"), self.read("changes/c/specs/product/other.md"))

    def test_other_element_than_the_one_that_is_resolved(self):
        place = self.title_of_two()
        self.prepare()
        self.answer()
        self.set(place, REQ2)
        self.assertIsNone(self.prepare(code=1, says=place + ": the answer for `Archiving` is 'REQ-000000000002'")[0])

    def test_place_left_only_because_there_was_nothing_to_choose(self):
        """Nobody decided about it, so it is taken in: the path beside the title had no element that can be used."""
        self.living(other=self.REFERS)
        self.rule("c", 1, self.HELD, self.SAYS % "Archiving")
        self.prepare()
        entry = next(p for p in self.data["places"] if p["place"].startswith("changes/c/"))
        self.assertEqual((entry["words"], entry["elements"], entry["answer"]), ("specs/product/clubs/lifecycle.md", {}, hive.LEAVE))
        self.once(puts=2, passes=1)

    def test_title_left_only_because_there_was_nothing_to_choose(self):
        """The element of its own specification that has the title holds a damaged ID, so the script left the place."""
        place = self.title_of_two()
        self.living(other=self.REFERS + self.ARCHIVING.replace("[SCN-", "[REQ-"))
        self.prepare()
        entry = next(p for p in self.data["places"] if p["place"] == place)
        self.assertEqual((entry["elements"], entry["answer"]), ({}, hive.LEAVE))
        fingerprint, _ = self.prepared()
        self.assertEqual(self.run_tool("upgrade", "--write", self.request, "--prepared", fingerprint)[0], 0)
        self.assertIn("`Archiving` [REQ-000000000001] in", self.read("changes/c/specs/product/other.md"))

    def test_change_that_does_not_fit_with_the_conversion_either(self):
        """The boundary stays: such a reference is named at every run, is not converted, and starts nothing alone."""
        self.living(other=self.REFERS)
        self.rule("c", 1, self.HELD.replace("do x", "do z"), self.SAYS % "Club deletion")
        delta = self.read("changes/c/specs/product/other.md")
        self.assertIn("its target cannot be resolved", self.upgrade())
        self.assertEqual(self.read("changes/c/specs/product/other.md"), delta)
        for command in ((), ("--prepare", self.request)):
            out = self.fits("upgrade", *command)
            self.assertIn("Nothing can be converted now", out)
            self.assertIn("its target cannot be resolved", out)
        self.assertFalse(os.path.exists(self.request))

    def test_fault_reference_left_for_the_next_run(self):
        """The verification finds it by itself, whatever the preparation took in."""
        self.living(other=self.REFERS)
        self.rule("c", 1, self.HELD, self.SAYS % "Club deletion")
        fingerprint, _ = self.prepared()
        says = "changes/c/specs/product/other.md, line 12: `Club deletion` would still be a reference by title and path"
        with patch.object(hive.Conversion, "newly_resolved", lambda work: False):
            self.assertIsNone(self.prepare(code=1, says=("Not prepared.", says))[0])
            self.not_written(fingerprint, says)

    def test_nothing_is_written_for_another_conversion(self):
        self.earlier()
        fingerprint, _ = self.prepared("Case")
        self.not_written("0" * 20, "gives another conversion")
        self.edit(lambda d: d["places"][1].update(answer=ident("REQ", 9)))
        self.not_written(fingerprint, "gives another conversion")
        self.edit(lambda d: (d["places"][1].update(answer=hive.LEAVE), d["headings"][0].update(id="REQ-0000000000ZZ")))
        self.not_written(fingerprint, "gives another conversion")
        self.edit(lambda d: d["headings"].pop())
        self.not_written(fingerprint, "has no ID in the request file")
        self.edit(lambda d: d["headings"][0].update(id=REQ1))
        self.not_written(fingerprint, "is no unused ID")

    def test_file_that_changed_since(self):
        self.earlier(("c", RESTORATION, CAP))
        fingerprint, _ = self.prepared()
        for path, text, says in (("specs/product/other.md", self.REFERS + "\nMore.\n", "specs/product/other.md changed"), ("specs/product/new.md", new_spec_file(700), "specs/product/new.md is new"),
                                 ("changes/c/idea.md", idea(["x"]), "changes/c/idea.md changed")):
            old = self.read(path) if self.exists(path) else None
            self.write(path, text)
            self.not_written(fingerprint, says)
            os.remove(os.path.join(self.root, path))
            self.not_written(fingerprint, path + (" is gone" if old else "") if old else "") if old else None
            if old:
                self.write(path, old)
        self.assertEqual(self.run_tool("upgrade", "--write", self.request, "--prepared", fingerprint)[0], 0)

    def test_what_cannot_be_combined(self):
        self.earlier()
        for argv, says in ((("--write", self.request), "with --prepared"), (("--prepared", "x"), "with --prepared"),
                           (("--prepare", self.request, "--write", self.request, "--prepared", "x"), "give --prepare"),
                           (("--prepare", os.path.join(self.root, "changes", "r.json")), "outside the project"),
                           (("--write", self.request, "--prepared", "x"), "there is no request file")):
            self.refuses("upgrade", *argv, says=says, code=2)
        for text in ("no json", "[]", '{"places": []}'):
            with open(self.request, "w") as f:
                f.write(text)
            self.refuses("upgrade", "--prepare", self.request, says="request file", code=2)
            with open(self.request) as f:
                self.assertEqual(f.read(), text)

    def test_second_file_that_cannot_be_written(self):
        self.earlier()
        fingerprint, _ = self.prepared()
        calls = []

        def failing(a, b, real=os.replace):
            calls.append(b)
            if len(calls) == 2:
                raise OSError("disk full")
            return real(a, b)
        with patch.object(os, "replace", failing):
            self.not_written(fingerprint, "disk full", "Every file was put back as it was")
        self.assertTrue(calls[0].endswith("lifecycle.md") and calls[1].endswith("other.md"), "the specification whose headings get IDs comes first")
        self.assertTrue(os.path.exists(self.request))

    def test_order_of_the_files(self):
        """Headings first, then files with settled places or a Before only, then those with a reference by title and path."""
        self.earlier(("a", RULE % op("### Requirement: Rule", 1, ident("REQ", 9), before=RULE_BEFORE, after="It SHALL y."), OTHER))
        self.write("specs/product/zz.md", new_spec_file(700, "Zz", "It SHALL x as `specs/product/other.md` says."))
        self.write("specs/product/zzz.md", new_spec_file(710, "Zzz").replace(" [SCN-000000000710]", ""))
        self.prepare()
        self.answer("specs/product/other.md")
        self.prepare()
        work = hive.Conversion(self.root, hive.Request(self.request)).run()
        self.assertEqual([os.path.relpath(p, self.root).replace(os.sep, "/") for p, _ in work.plan()],
                         ["specs/" + CAP, "specs/product/zzz.md", "changes/a/specs/product/other.md", "specs/product/zz.md", "specs/product/other.md"])

    def test_links_that_may_be_affected(self):
        self.earlier()
        link = "[d](%s#club-deletion)"
        for path, to in (("README.md", "specs/product/clubs/lifecycle.md"), ("docs/a.md", "../specs/product/clubs/lifecycle.md"), ("docs/b.md", "../specs/product/other.md"),
                         (".hidden/c.md", "../specs/product/clubs/lifecycle.md"), ("docs/d.txt", "../specs/product/clubs/lifecycle.md")):
            self.write(path, link % to + " and [whole](%s)\n" % to + (link % to if path == "README.md" else ""))
        _, out = self.prepared(says=("LINKS THAT MAY BE AFFECTED: 3 in 2 file(s)\n  README.md: 2\n  docs/a.md: 1\n  Searched were", "is not established"))
        self.assertNotIn("links", self.fits("status") + self.run_tool("validate")[1] + self.fits("upgrade"))


UNIT = ".old.hive-migrate"
PARTS = ("product/u/a.md", "product/u/b.md", "product/u/c.md")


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

    def test_nothing_stands_and_a_delta_stands_outside_both_collections(self):
        self.staged()
        self.assertEqual(self.run_tool("consolidate", UNIT, "--dry-run")[0], 0)
        os.rename(os.path.join(self.root, "changes", UNIT, "specs", PARTS[1]), os.path.join(self.root, "changes", UNIT, "specs", "b.md"))
        self.refuses("validate", UNIT, says="outside specs/product/ and specs/technical/")
        self.refuses("consolidate", UNIT, says=("Not consolidated", "changes/%s/specs/b.md" % UNIT))

    def test_all_of_it_stands(self):
        self.staged(*PARTS)
        out = self.fits("validate", UNIT)
        self.assertIn("only the cleanup is outstanding", out)
        for word in ("already", "does not fit", "taken"):
            self.assertNotIn(word, out)
        self.assertNotIn(UNIT, self.fits("status"))
        self.fits("validate")

    def test_a_part_stands(self):
        self.staged("product/u/b.md")
        self.change("c", RESTORATION)
        rows = ("specs/product/u/a.md: is missing", "specs/product/u/b.md: stands exactly as staged", "specs/product/u/c.md: is missing", "written in part")
        self.refuses("validate", UNIT, says=rows)
        self.refuses("validate", says=rows + ("changes/%s/" % UNIT,))
        for command in (("status",), ("status", "c")):
            out = self.fits(*command)
            for text in rows + ("changes/%s/" % UNIT,):
                self.assertIn(text, out)
        data = json.loads(self.run_tool("status", "--json")[1])["migration_units_in_part"]
        self.assertEqual(data[0]["specifications"], {"product/u/a.md": "missing", "product/u/b.md": "stands", "product/u/c.md": "missing"})

    def test_differences_nobody_sees(self):
        for change, said in (
                (lambda t: t.replace("\n", "\r\n"), "line endings: specs/ has CRLF where the other has LF, first in line 1"),
                (lambda t: "\ufeff" + t, "only specs/ begins with a byte order mark"),
                (lambda t: t.replace("do 1.", "do 1. "), "line 9 (specs/: line 9)"),
                (lambda t: t + "\n", "ends with 1 line break(s), specs/ with 2")):
            self.staged("product/u/b.md")
            self.write("specs/product/u/b.md", change(self.part(1)))
            out = self.refuses("validate", UNIT, says=("specs/product/u/b.md: stands there and differs", "differs from what is staged: specs/product/u/b.md; missing: specs/product/u/a.md, specs/product/u/c.md"))
            self.assertIn(said.replace(" (specs/: line 9)", ""), out)
        self.write("specs/product/u/b.md", self.part(1).encode().replace(b"do 1.", b"do \xe9."))
        self.refuses("validate", UNIT, says="a byte that is not UTF-8 (0xE9)")

    def test_compared_while_a_specification_lacks_ids(self):
        self.staged(*PARTS)
        lacking = OTHER_SPEC.replace(" [SCN-000000000009]", "")
        self.living(other=lacking)
        judged = ("Whether its deltas fit was not judged", "specs/product/other.md: 1 without an ID")
        out = self.refuses("validate", UNIT, says=("specs/product/u/b.md: stands exactly as staged", "only the cleanup is outstanding") + judged)
        self.assertNotIn("fits", out)
        self.write("specs/product/u/b.md", self.part(1).replace("do 1.", "do 1. ") + "\n#### Scenario: By hand\n" + STEPS)
        self.refuses("validate", UNIT, says=("specs/product/u/b.md: stands there and differs", "By hand", "has a space",
                                             "specs/product/u/b.md: 1 without an ID") + judged)
        for command in ("consolidate", "project", "assign"):
            self.assertNotIn("stands", self.refuses(command, UNIT, says="Not done: specifications in specs/ lack IDs"))

    def test_changes_that_touch_the_unit_wait(self):
        self.staged("product/u/b.md")
        for name, delta, cap in (
                ("targets", "# Part 1 [SPEC-000000000610]\n\n" + op("## RENAMED Specification", 1, ident("SPEC", 610), before="Part 1", after="X"), "product/u/b.md"),
                ("refers", HEAD + modified(restate(2, after="It SHALL x as [REQ-000000000610] says.")), CAP),
                ("refers-to-what-is-missing", HEAD + modified(restate(3, after="It SHALL x as [REQ-000000000600] says.")), CAP),
                ("takes-the-place", new_spec(700), "product/u/c.md")):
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
            self.change("c", new_spec(700), cap="product/u/d.md")
            self.fits()

    def test_staged_operation_is_none_of_a_pending_change(self):
        self.staged()
        self.change("c", HEAD + modified(restate(depends=ident("DELTA", 601))))
        self.refuses("validate", "c", says="'DELTA-000000000601', which no pending change holds")

    def test_directory_that_is_gone(self):
        self.staged("product/u/b.md")
        shutil.rmtree(os.path.join(self.root, "changes", UNIT))
        self.assertNotIn("migrat", self.fits("status").replace("old.hive-migrate.log.md", ""))
        self.fits("validate")


class FinishingAndWithdrawing(Staged):
    """The scenarios on a staged unit in Consolidation; requirement Withdrawing a migration unit."""

    def specs(self):
        return {p: h for p, h in self.tree().items() if p.startswith("specs/")}

    def rest(self):
        return {p: h for p, h in self.tree().items() if not p.startswith("specs/product/u/")}

    def test_whole_unit_is_written(self):
        self.staged()
        code, out = self.run_tool("consolidate", UNIT)
        self.assertEqual(code, 0, out)
        for n, cap in enumerate(PARTS):
            self.assertIn("created: specs/" + cap, out)
            self.assertEqual(self.read("specs/" + cap), self.part(n))
        self.fits("validate", UNIT)

    def test_only_what_is_missing_is_written(self):
        self.staged("product/u/b.md")
        path = os.path.join(self.root, "specs", "product", "u", "b.md")
        os.utime(path, (1000000000, 1000000000))
        before, rest = os.stat(path), self.rest()
        code, out = self.run_tool("consolidate", UNIT)
        self.assertEqual(code, 0, out)
        after = os.stat(path)
        self.assertEqual((after.st_mtime_ns, after.st_ino), (before.st_mtime_ns, before.st_ino))
        self.assertEqual([self.read("specs/" + cap) for cap in PARTS], [self.part(n) for n in range(3)])
        self.assertNotIn("created: specs/product/u/b.md", out)
        self.assertIn("Untouched, because they stood there exactly as staged: specs/product/u/b.md", out)
        self.assertEqual(self.rest(), rest)

    def test_unit_that_stands_completely(self):
        self.staged(*PARTS)
        self.assertIn("Nothing remains to be consolidated", self.fits("consolidate", UNIT))

    def test_specification_that_differs(self):
        self.staged("product/u/b.md")
        self.write("specs/product/u/b.md", self.part(1).replace("do 1.", "do 1. "))
        for command in ("consolidate", "withdraw"):
            self.refuses(command, UNIT, says=("specs/product/u/b.md", "differs", "Nothing was changed"))

    def test_reference_of_what_stands_to_something_that_was_removed_since(self):
        self.staged("product/u/a.md", text="The system SHALL x as [REQ-000000000009] says.")
        self.write("specs/" + OTHER, OTHER_SPEC.replace("REQ-000000000009", "REQ-000000000019"))
        self.refuses("consolidate", UNIT, says=("specs/product/u/a.md", "requirement 'Part 0 rule'", "'REQ-000000000009' leads to nothing"))

    def test_reference_of_what_stands_to_what_is_missing(self):
        self.staged("product/u/a.md", text="The system SHALL x as [REQ-000000000620] says.")
        self.assertEqual(self.run_tool("consolidate", UNIT)[0], 0)
        self.fits("validate")

    def test_reference_to_nothing_outside_the_unit(self):
        self.staged("product/u/a.md")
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
        self.staged("product/u/b.md")
        before = self.tree()
        self.failing("replace", 2)
        self.assertEqual(self.run_tool("consolidate", UNIT)[0], 1)
        self.assertEqual(self.tree(), before)

    def test_withdrawing_what_was_written(self):
        self.staged("product/u/b.md")
        rest = self.rest()
        code, out = self.run_tool("withdraw", UNIT)
        self.assertEqual(code, 0, out)
        self.assertIn("removed: specs/product/u/b.md", out)
        self.assertEqual(self.tree(), rest)
        self.assertFalse(self.exists("specs/product/u"))
        self.assertTrue(self.exists("specs/product/clubs"))
        self.refuses("withdraw", UNIT, says="nothing of it stands")

    def test_folder_that_holds_something_else_stays(self):
        self.staged("product/u/b.md")
        self.write("specs/product/u/mine.md", OTHER_SPEC.replace("000000000009", "000000000008"))
        self.assertEqual(self.run_tool("withdraw", UNIT)[0], 0)
        self.assertEqual(os.listdir(os.path.join(self.root, "specs", "product", "u")), ["mine.md"])

    def test_withdrawing_is_refused(self):
        self.staged(*PARTS)
        self.refuses("withdraw", UNIT, says="is not taken back")
        self.staged("product/u/b.md")
        for cap in ("product/u/a.md", "product/u/c.md"):
            os.remove(os.path.join(self.root, "specs", cap))
        self.change("c", RESTORATION)
        self.refuses("withdraw", "c", says="not the staging directory")
        self.change(".x", RESTORATION)
        self.refuses("withdraw", ".x", says="not the staging directory")
        self.write("changes/%s/specs/product/u/c.md" % UNIT, "# Part\n\n## Purpose\nx\n\n" + Assigning.ADDS % "R")
        self.refuses("withdraw", UNIT, says="the delta is not completed")
        self.write("changes/%s/specs/product/u/c.md" % UNIT, HEAD + modified(restate()))
        self.refuses("withdraw", UNIT, says="does not introduce a specification")

    def test_removing_that_fails_midway(self):
        self.staged("product/u/a.md", "product/u/b.md")
        before = self.tree()
        self.failing("remove", 2)
        code, out = self.run_tool("withdraw", UNIT)
        self.assertEqual(code, 1)
        self.assertIn("put back", out)
        self.assertEqual(self.tree(), before)


STORAGE, NEW, UNIT_SPEC = "technical/storage.md", PARTS[0], ident("SPEC", 20)
KEEPS = """# Storage [SPEC-000000000020]

## Purpose
Where data is kept.

## Requirements

### Requirement: Database [REQ-000000000020]
The system SHALL keep its data in one database.

#### Scenario: Case [SCN-000000000020]
- **WHEN** x
- **THEN** y

## Notes
Kept by hand.
"""
WIDER = "Where data is kept and how it is backed up."
BACKUPS = """### Requirement: Backups [REQ-000000000301]
The system SHALL back up its data daily.

"""
SECRECY = """### Requirement: Secrecy [REQ-000000000302]
The system SHALL encrypt what `Backups` [REQ-000000000301] writes.

**Rationale:** A backup leaves the building.

#### Scenario: Backup is written [SCN-000000000302]
- **WHEN** x
- **THEN** y

"""
LIMIT = """
### Requirement: Limit [REQ-000000000310]
The system SHALL do x once.
"""


def added_requirement(number, text):
    """The operation that adds a requirement, from the text it has in the specification afterwards."""
    head, body = text.split("\n", 1)
    return "%s [%s]\n**Creates:** %s\n\n%s" % (head.split(" [")[0], ident("DELTA", number), ident("REQ", number), body)


ADDS = "## ADDED Requirements\n\n" + added_requirement(301, BACKUPS) + added_requirement(302, SECRECY)
WIDENS = op("## MODIFIED Purpose", 300, UNIT_SPEC, before="Where data is kept.", after=WIDER)
ADDS_TO_OTHER = "# Other [SPEC-000000000009]\n\n## ADDED Requirements\n\n" + added_requirement(310, LIMIT.lstrip("\n"))


def with_additions(text=KEEPS, purpose=True, requirements=BACKUPS + SECRECY):
    """The specification with what the unit adds, written out by hand."""
    if purpose:
        text = text.replace("Where data is kept.\n", WIDER + "\n")
    return text.replace("## Notes", requirements + "## Notes")


class StagedAdditions(Staged):
    """A staged unit with a new specification and two deltas that add to existing ones, one of each kind."""

    def unit(self, *standing, purpose=True, new=True, living=KEEPS):
        for folder in ("specs", "changes"):
            shutil.rmtree(os.path.join(self.root, folder), ignore_errors=True)
        self.living(other=OTHER_SPEC + (LIMIT if OTHER in standing else ""))
        self.write("specs/" + STORAGE, with_additions(living, purpose) if STORAGE in standing else living)
        if new:
            self.write("changes/%s/specs/%s" % (UNIT, NEW), new_spec(600, "Part 0", "The system SHALL do 0."))
        if NEW in standing:
            self.write("specs/" + NEW, self.part(0))
        self.write("changes/%s/specs/%s" % (UNIT, STORAGE), "# Storage [%s]\n\n" % UNIT_SPEC + (WIDENS if purpose else "") + ADDS)
        self.write("changes/%s/specs/%s" % (UNIT, OTHER), ADDS_TO_OTHER)
        self.write("changes/old.hive-migrate.log.md", "# log\n")

    def alter(self, old, new, path=STORAGE):
        text = self.read("specs/" + path)
        self.assertEqual(text.count(old), 1, old)
        self.write("specs/" + path, text.replace(old, new))


def adds(path, state):
    """The line of the report on what a unit adds to a specification."""
    return "specs/%s: what the unit adds to it %s" % (path, {"stands": "stands exactly as staged", "missing": "is missing",
                                                            "differs": "stands there and differs"}[state])


class StagedUnitThatAdds(StagedAdditions):
    """Scenario: Delta that adds to an existing specification, in Staged migration unit."""

    def test_nothing_of_it_stands(self):
        for purpose in (True, False):
            self.unit(purpose=purpose)
            out = self.fits("validate", UNIT)
            for text in (adds(STORAGE, "missing"), adds(OTHER, "missing"), "specs/%s: is missing" % NEW,
                         "nothing of it stands in specs/; it can be consolidated where its deltas fit"):
                self.assertIn(text, out)
            self.assertEqual(out.count(": fits the projected state"), 3)
            self.assertNotIn(UNIT, self.fits("status") + self.fits("validate"))

    def test_all_of_it_stands(self):
        for purpose in (True, False):
            self.unit(STORAGE, OTHER, NEW, purpose=purpose)
            out = self.fits("validate", UNIT)
            for text in (adds(STORAGE, "stands"), adds(OTHER, "stands"), "specs/%s: stands exactly as staged" % NEW,
                         "only the cleanup is outstanding"):
                self.assertIn(text, out)
            self.assertNotIn(UNIT, self.fits("status") + self.fits("validate"))

    def test_what_consolidating_writes_stands(self):
        for living in (KEEPS, KEEPS.replace("\n", "\r\n"), KEEPS.split("\n## Notes")[0], KEEPS.replace("kept.\n", "kept.\n\n")):
            for purpose in (True, False):
                self.unit(purpose=purpose, living=living)
                self.assertEqual(self.run_tool("consolidate", UNIT)[0], 0)
                self.assertIn(adds(STORAGE, "stands"), self.fits("validate", UNIT))

    def test_what_else_the_specification_holds_is_not_compared(self):
        later = "### Requirement: Later [REQ-000000000399]\nThe system SHALL y.\n\n"
        for old, new in (("## Notes", later + "## Notes"), ("in one database", "in two databases"), ("Kept by hand.\n", "Kept.\n\n\n"),
                         ("### Requirement: Backups", later + "### Requirement: Backups"), ("## Notes", "\n\n## Notes"),
                         ("# Storage [", "# Store [")):
            self.unit(STORAGE, OTHER, NEW)
            self.alter(old, new)
            self.assertIn(adds(STORAGE, "stands"), self.fits("validate", UNIT))

    def test_what_differs(self):
        backups = "requirement 'Backups' [REQ-000000000301]"
        for old, new, said in (
                (BACKUPS, "", (backups + " is not there", "requirement 'Secrecy' [REQ-000000000302] stands exactly", "the Purpose stands exactly")),
                (WIDER, "Where data is kept.", ("the Purpose is not the one the delta gives", backups + " stands exactly")),
                ("data daily.\n", "data daily. \n", (backups + " differs", "line 2, column 41: what is staged has the end of the line, specs/ has a space")),
                ("data daily.\n", "data daily.\r\n", (backups + " differs", "line endings: specs/ has CRLF where the other has LF, first in line 2 (1 line(s))")),
                ("leaves the building", "is heavy", ("requirement 'Secrecy' [REQ-000000000302] differs", "  | **Rationale:** A backup is heavy.")),
                ("#### Scenario: Backup is written", "#### Note\nx\n\n#### Scenario: Backup is written", ("requirement 'Secrecy' [REQ-000000000302] differs", "#### Note"))):
            with self.subTest(said[0]):
                self.unit(STORAGE)
                self.alter(old, new)
                self.refuses("validate", UNIT, says=(adds(STORAGE, "differs"), adds(OTHER, "missing"),
                                                     "differs from what is staged: specs/%s; missing: " % STORAGE) + said)
                self.assertIn(adds(STORAGE, "differs"), self.fits("status"))

    def test_only_the_purpose_stands(self):
        self.unit()
        self.alter("Where data is kept.", WIDER)
        self.refuses("validate", UNIT, says=(adds(STORAGE, "differs"), "the Purpose stands exactly", "requirement 'Backups' [REQ-000000000301] is not there"))

    def test_what_is_said_of_a_unit_with_both_shapes(self):
        states = {True: "stands", False: "missing"}
        for standing in ((NEW,), (STORAGE,), (STORAGE, NEW), (OTHER,)):
            self.unit(*standing)
            rows = (adds(STORAGE, states[STORAGE in standing]), adds(OTHER, states[OTHER in standing]), "changes/%s/" % UNIT,
                    "it is written in part: a part of it stands in specs/ exactly as staged, and the rest is missing")
            self.refuses("validate", UNIT, says=rows[:2] + rows[3:])
            self.refuses("validate", says=rows)
            out = self.fits("status")
            for text in rows:
                self.assertIn(text, out)
            data = json.loads(self.run_tool("status", "--json")[1])["migration_units_in_part"]
            self.assertEqual(data[0]["specifications"], {cap: states[cap in standing] for cap in (NEW, OTHER, STORAGE)})

    def test_changes_that_touch_it_wait(self):
        keeps, storage = "### Requirement: Database", "# Storage [%s]\n\n" % UNIT_SPEC
        statement = "The system SHALL keep its data in one database.\n"
        for name, standing, delta, cap, says in (
                ("targets", (STORAGE,), storage + modified(op("### Requirement: Backups", 1, ident("REQ", 301), before="The system SHALL back up its data daily.", after="It SHALL x.")), STORAGE, "uses REQ-000000000301"),
                ("refers", (OTHER,), HEAD + modified(restate(2, after="It SHALL x as [REQ-000000000310] says.")), CAP, "uses REQ-000000000310"),
                ("refers to what is missing", (NEW,), HEAD + modified(restate(3, after="It SHALL x as [REQ-000000000301] says.")), CAP, "uses REQ-000000000301"),
                ("changes the Purpose", (STORAGE,), storage + op("## MODIFIED Purpose", 4, UNIT_SPEC, before=WIDER, after="X."), STORAGE, "changes the Purpose of its specification specs/" + STORAGE),
                ("changes the Purpose that is not changed yet", (NEW,), storage + op("## MODIFIED Purpose", 5, UNIT_SPEC, before="Where data is kept.", after="X."), STORAGE, "changes the Purpose of its specification specs/" + STORAGE)):
            with self.subTest(name):
                self.unit(*standing)
                self.change("c", delta, cap=cap)
                out = self.refuses("validate", "c", says=("the migration unit staged in changes/%s/ stands in specs/ only in part" % UNIT, says))
                self.assertEqual(len(re.findall(r"^  - ", out, re.M)), 1, out)
        for standing in ((STORAGE,), (NEW,)):
            self.unit(*standing)
            self.change("free", storage + modified(op(keeps, 6, ident("REQ", 20), before=statement, after="The system SHALL keep its data.")), cap=STORAGE)
            self.fits("validate", "free")
            shutil.rmtree(os.path.join(self.root, "changes", "free"))
            self.change("free", "# Other [SPEC-000000000009]\n\n" + op("## MODIFIED Purpose", 7, ident("SPEC", 9), before="Something else.", after="X."), cap=OTHER)
            self.fits("validate", "free")

    def test_specification_that_is_gone(self):
        gone = "specs/%s: cannot be said (the delta does not fit: no specification holds '%s', the one it adds to)" % (STORAGE, UNIT_SPEC)
        for standing in ((), (NEW,)):
            self.unit(*standing)
            os.remove(os.path.join(self.root, "specs", STORAGE))
            out = self.refuses("validate", UNIT, says=gone)
            self.assertNotIn(STORAGE + ": what the unit adds", out)
            self.assertNotIn("the rest is missing", out)
            self.assertIn("it cannot be said of specs/" + STORAGE, out)
            if not standing:
                self.assertIn("specs/%s: does not fit the projected state" % STORAGE, out)
                self.assertNotIn(UNIT, self.fits("status"))
                continue
            self.refuses("validate", says=(gone, "changes/%s/" % UNIT, "it is written in part"))
            self.assertIn(gone, self.fits("status"))
            self.change("c", HEAD + modified(restate(3, after="It SHALL x as [REQ-000000000301] says.")))
            self.refuses("validate", "c", says="stands in specs/ only in part")

    def test_compared_while_a_specification_lacks_ids(self):
        self.unit(STORAGE, OTHER, NEW)
        self.write("specs/" + CAP, LIVING.replace(" [REQ-000000000001]", ""))
        said = ("Whether its deltas fit was not judged", "specs/%s: 1 without an ID" % CAP)
        self.refuses("validate", UNIT, says=(adds(STORAGE, "stands"), "only the cleanup is outstanding") + said)
        self.alter("data daily.", "data daily. ")
        self.refuses("validate", UNIT, says=(adds(STORAGE, "differs"), "has a space") + said)

    def test_upgrade_leaves_the_specification_alone_from_the_moment_it_is_staged(self):
        """Stays as it was: Specification of a staged migration unit, for a delta that adds and before anything is written."""
        self.unit(living=KEEPS.replace(" [SCN-000000000020]", ""))
        out = self.fits("upgrade")
        self.assertIn("Nothing can be converted now, and the project is not up to date", out)
        self.assertIn("specs/%s: 1 without an ID. It belongs to the migration unit staged in changes/%s/" % (STORAGE, UNIT), out)
        shutil.rmtree(os.path.join(self.root, "changes", UNIT))
        self.assertIn("CAN BE CONVERTED\n  specs/%s: 1 without an ID" % STORAGE, self.fits("upgrade"))


class FinishingAndWithdrawingAdditions(StagedAdditions):
    """Consolidation and Withdrawing a migration unit, as Delta that adds to an existing specification extends them."""

    failing = FinishingAndWithdrawing.failing
    WRITTEN = {NEW: new_spec_file(600, "Part 0", "The system SHALL do 0."), STORAGE: with_additions(), OTHER: OTHER_SPEC + LIMIT}

    def held(self):
        return {cap: self.read("specs/" + cap) if self.exists("specs/" + cap) else None for cap in self.WRITTEN}

    def test_only_what_is_missing_is_written(self):
        for standing in ((NEW,), (STORAGE,), (STORAGE, OTHER), (NEW, OTHER)):
            with self.subTest(standing):
                self.unit(*standing)
                stats = {}
                for cap in standing:
                    path = os.path.join(self.root, "specs", *cap.split("/"))
                    os.utime(path, (1000000000, 1000000000))
                    stats[path] = os.stat(path)
                rest = {p: h for p, h in self.tree().items() if p[len("specs/"):] not in self.WRITTEN}
                code, out = self.run_tool("consolidate", UNIT)
                self.assertEqual(code, 0, out)
                self.assertEqual(self.held(), self.WRITTEN)
                for path, before in stats.items():
                    after = os.stat(path)
                    self.assertEqual((after.st_mtime_ns, after.st_ino), (before.st_mtime_ns, before.st_ino))
                self.assertIn("Untouched, because they stood there exactly as staged: " + ", ".join("specs/" + c for c in sorted(standing)), out)
                for cap in self.WRITTEN:
                    self.assertEqual("%s: specs/%s" % ("created" if cap == NEW else "changed", cap) in out, cap not in standing)
                self.assertEqual({p: h for p, h in self.tree().items() if p[len("specs/"):] not in self.WRITTEN}, rest)
                self.assertIn("Nothing remains to be consolidated", self.fits("consolidate", UNIT))

    def test_judged_as_a_whole_before_anything_is_written(self):
        """A reference of what stands that leads to nothing keeps the rest from being written."""
        self.unit(STORAGE)
        bad = ("writes.", "writes, as [REQ-000000000077] says.")
        self.alter(*bad)
        self.write("changes/%s/specs/%s" % (UNIT, STORAGE), self.read("changes/%s/specs/%s" % (UNIT, STORAGE)).replace(*bad))
        self.assertIn(adds(STORAGE, "stands"), self.run_tool("validate", UNIT)[1])
        self.refuses("consolidate", UNIT, says=("Nothing was changed", "'REQ-000000000077' leads to nothing"))

    def test_write_that_fails_midway(self):
        for standing in ((NEW,), (STORAGE,)):
            self.unit(*standing)
            before = self.tree()
            with patch.object(hive.os, "replace", side_effect=[None, OSError("not permitted")]):
                code, out = self.run_tool("consolidate", UNIT)
            self.assertEqual(code, 1)
            self.assertIn("Every file was put back as it was", out)
            self.assertEqual(self.tree(), before)

    def test_what_differs_or_is_gone_is_refused(self):
        for standing in ((STORAGE,), (STORAGE, NEW)):
            self.unit(*standing)
            self.alter("data daily.", "data daily. ")
            for command in ("consolidate", "withdraw"):
                self.refuses(command, UNIT, says=("differs from what is staged: specs/" + STORAGE, "Nothing was changed", "has a space"))
        for standing in ((), (NEW,), (OTHER,)):
            self.unit(*standing)
            os.remove(os.path.join(self.root, "specs", STORAGE))
            self.refuses("consolidate", UNIT, says=("Nothing was changed", "'%s' leads to nothing: no specification holds it" % UNIT_SPEC))
            self.refuses("withdraw", UNIT, says=("Nothing was changed", "specs/%s: the delta does not fit: no specification holds '%s'" % (STORAGE, UNIT_SPEC)))

    def test_withdrawing_gives_back_the_file(self):
        shapes = {"a further section": KEEPS, "no scenario": KEEPS.split("\n#### Scenario")[0] + "\n## Notes\nx\n",
                  "CRLF": KEEPS.replace("\n", "\r\n"), "nothing after the requirements": KEEPS.split("\n## Notes")[0]}
        for name, living in shapes.items():
            for purpose in (True, False):
                with self.subTest(name, purpose=purpose):
                    self.unit(purpose=purpose, living=living)
                    self.write("specs/" + NEW, self.part(0))
                    before = self.tree()
                    os.remove(os.path.join(self.root, "specs", *NEW.split("/")))
                    self.assertEqual(self.run_tool("consolidate", UNIT)[0], 0)
                    self.assertNotEqual(self.read("specs/" + STORAGE), living)
                    os.remove(os.path.join(self.root, "specs", *NEW.split("/")))       # a part is missing again
                    code, out = self.run_tool("withdraw", UNIT)
                    self.assertEqual(code, 0, out)
                    before.pop("specs/" + NEW)
                    self.assertEqual(self.tree(), before)
                    self.assertIn("removed from specs/%s: requirement 'Backups' [REQ-000000000301], requirement 'Secrecy' [REQ-000000000302]" % STORAGE, out)
                    self.assertEqual("the Purpose of specs/%s is what it was before the unit" % STORAGE in out, purpose)
                    self.assertIn("removed from specs/%s: requirement 'Limit' [REQ-000000000310]" % OTHER, out)
                    self.refuses("withdraw", UNIT, says="nothing of it stands")

    def test_withdrawing_what_was_created_with_or_without_an_addition(self):
        for standing in ((NEW,), (NEW, STORAGE)):
            self.unit(*standing)
            code, out = self.run_tool("withdraw", UNIT)
            self.assertEqual(code, 0, out)
            self.assertIn("removed: specs/" + NEW, out)
            self.assertEqual("removed from specs/" + STORAGE in out, STORAGE in standing)
            self.assertEqual(self.held(), {NEW: None, STORAGE: KEEPS, OTHER: OTHER_SPEC})

    def test_everything_else_stays_byte_for_byte(self):
        """Also text that somebody changed since, and the shape of the file."""
        later = "### Requirement: Later [REQ-000000000399]\nThe system SHALL y.\n"
        for name, old, new in (("another requirement after it", "## Notes", later + "\n\n\n## Notes"), ("blank lines at the end", "Kept by hand.\n", "Kept.  \n\n\n"),
                               ("no line break at the end", "Kept by hand.\n", "Kept."), ("another text", "in one database", "in two databases \t"),
                               ("blank lines around the Purpose", "## Requirements", "\n\n## Requirements"), ("a byte order mark", "# Storage [", "\ufeff# Storage [")):
            with self.subTest(name):
                self.unit(STORAGE)
                self.alter(old, new)
                self.assertEqual(self.run_tool("withdraw", UNIT)[0], 0)
                self.assertEqual(self.read("specs/" + STORAGE), KEEPS.replace(old, new))

    def test_requirement_that_is_read_only_in_part_is_not_lost(self):
        """A heading the script does not read would be lost in what it writes, so nothing is written."""
        self.unit(STORAGE)
        self.alter("## Notes", "### Note\nBy hand.\n\n## Notes")
        self.assertIn(adds(STORAGE, "stands"), self.run_tool("validate", UNIT)[1])
        for command in ("withdraw", "consolidate"):
            self.refuses(command, UNIT, says=("Nothing was changed", "unexpected heading '### Note'"))

    def test_withdrawing_is_refused(self):
        self.unit()
        self.refuses("withdraw", UNIT, says="nothing of it stands")
        self.unit(STORAGE, OTHER, NEW)
        self.refuses("withdraw", UNIT, says="is not taken back")
        database, statement = ident("REQ", 20), "The system SHALL keep its data in one database.\n"
        for name, more in (("modifies", modified(op("### Requirement: Database", 400, database, before=statement, after="It SHALL x."))),
                           ("renames", "## RENAMED Requirements\n\n" + op("### Requirement: Database", 400, database, before="Database", after="Store")),
                           ("removes", "## REMOVED Requirements\n\n" + op("### Requirement: Database", 400, database, before=statement, reason="x")),
                           ("adds a scenario", modified("### Requirement: Database [%s]\n\n" % database, op("#### ADDED Scenario: More", 400, creates=ident("SCN", 400), body=STEPS)))):
            with self.subTest(name):
                self.unit(NEW)
                path = "changes/%s/specs/%s" % (UNIT, STORAGE)
                self.write(path, self.read(path) + "\n" + more)
                self.refuses("withdraw", UNIT, says="specs/%s: the delta does not introduce a specification" % STORAGE)
                self.assertIn("it cannot be said of specs/" + STORAGE, self.run_tool("validate", UNIT)[1])

    def test_removing_that_fails_midway(self):
        self.unit(NEW, STORAGE)
        before = self.tree()
        self.failing("remove", 1)
        code, out = self.run_tool("withdraw", UNIT)
        self.assertEqual(code, 1)
        self.assertIn("put back", out)
        self.assertEqual(self.tree(), before)

    def test_specification_that_was_moved(self):
        self.unit(STORAGE)
        moved = "technical/data/storage.md"
        self.write("specs/" + moved, self.read("specs/" + STORAGE))
        os.remove(os.path.join(self.root, "specs", *STORAGE.split("/")))
        self.refuses("validate", UNIT, says=adds(moved, "stands"))
        self.assertEqual(self.run_tool("withdraw", UNIT)[0], 0)
        self.assertEqual(self.read("specs/" + moved), KEEPS)
        self.assertFalse(self.exists("specs/" + STORAGE))

    def test_delta_that_changes_standing_text_is_still_carried_out(self):
        """Stays as it was: the deltas of a unit are consolidated whatever they do, and the skill stages no such delta."""
        self.unit()
        path = "changes/%s/specs/%s" % (UNIT, STORAGE)
        self.write(path, self.read(path) + "\n" + modified(op("### Requirement: Database", 400, ident("REQ", 20),
                                                             before="The system SHALL keep its data in one database.\n", after="It SHALL x.")))
        self.assertEqual(self.run_tool("consolidate", UNIT)[0], 0)
        self.assertIn("\nIt SHALL x.\n", self.read("specs/" + STORAGE))

    def test_nothing_is_kept_for_it(self):
        """Stays as it was: Nothing to put back."""
        self.unit()
        self.refuses("consolidate", UNIT, "--keep", says="nothing is kept for a migration unit")
        self.refuses("consolidate", UNIT, "--put-back", self.root, says="is the staging directory of a migration unit")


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
        self.assertEqual(there, ["product/u/a.md"])
        self.assertEqual(self.read("specs/product/u/a.md"), self.part(0))
        left = [n for n in os.listdir(os.path.join(self.root, "specs", "product", "u")) if n.endswith(".tmp")]
        self.assertEqual(len(left), 2, "temporary files stay after a killed process")

        rows = ("specs/product/u/a.md: stands exactly as staged", "specs/product/u/b.md: is missing", "specs/product/u/c.md: is missing", "written in part")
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

    def test_unit_that_adds_to_an_existing_specification(self):
        """The same for a unit with both shapes of delta: the process dies after the first file, one it adds to."""
        both = StagedAdditions.unit
        both(self)
        self.change("touches", HEAD + modified(restate(2, after="It SHALL x as [REQ-000000000310] says.")))
        self.change("free", HEAD + modified(restate(3)))
        staged = {p: h for p, h in self.tree().items() if UNIT in p}
        self.assertTrue(self.killed(self.CHILD), "the marker never came: the process was not killed where the test says")
        self.assertEqual((self.read("specs/" + OTHER), self.read("specs/" + STORAGE), self.exists("specs/" + NEW)),
                         (OTHER_SPEC + LIMIT, KEEPS, False))
        for code, command in ((1, ("validate", UNIT)), (0, ("status",)), (1, ("validate",))):
            status, out = self.run_fresh(self.root, *command)
            self.assertEqual(status, code, out)
            for text in (adds(OTHER, "stands"), adds(STORAGE, "missing"), "specs/%s: is missing" % NEW, "written in part"):
                self.assertIn(text, out)
        status, out = self.run_fresh(self.root, "validate", "touches")
        self.assertEqual(status, 1)
        self.assertIn("uses REQ-000000000310", out)
        self.assertEqual(self.run_fresh(self.root, "validate", "free")[0], 0)
        with tempfile.TemporaryDirectory() as second:
            copy_ = os.path.join(second, "project")
            shutil.copytree(self.root, copy_)
            status, out = self.run_fresh(copy_, "withdraw", UNIT)
            self.assertEqual(status, 0, out)
            with open(os.path.join(copy_, "specs", OTHER), encoding="utf-8") as f:
                self.assertEqual(f.read(), OTHER_SPEC)
        status, out = self.run_fresh(self.root, "consolidate", UNIT)
        self.assertEqual(status, 0, out)
        self.assertEqual({cap: self.read("specs/" + cap) for cap in (NEW, STORAGE, OTHER)}, FinishingAndWithdrawingAdditions.WRITTEN)
        self.assertEqual({p: h for p, h in self.tree().items() if UNIT in p}, staged)

    def test_conversion_that_is_killed_after_its_first_file(self):
        self.living(Converting.LACKING, Converting.REFERS)
        with tempfile.TemporaryDirectory() as outside:
            request = os.path.join(outside, "request.json")
            self.run_tool("upgrade", "--prepare", request)
            with open(request, encoding="utf-8") as f:
                data = json.load(f)
            for place in data["places"]:
                place["answer"] = hive.LEAVE
            with open(request, "w", encoding="utf-8") as f:
                json.dump(data, f)
            fingerprint = re.search(r"Fingerprint: (\w+)", self.run_tool("upgrade", "--prepare", request)[1]).group(1)
            child = self.CHILD.replace('"consolidate", unit', '"upgrade", "--write", %r, "--prepared", %r' % (request, fingerprint))
            self.assertTrue(self.killed(child), "the marker never came: the process was not killed where the test says")
        self.assertEqual(hive.parse_living(self.read("specs/" + CAP)).lacking(), [], "the specification that gets IDs is replaced")
        self.assertEqual(self.read("specs/product/other.md"), Converting.REFERS)
        status, out = self.run_fresh(self.root, "upgrade")
        self.assertIn("CAN BE CONVERTED\n  specs/product/other.md, line 9: `Club deletion` means requirement 'Club deletion' [REQ-", out)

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
