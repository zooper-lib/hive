"""Checks of the instructions in plugin/ that need no agent.

Run with: python3 -m unittest discover tests/instructions
"""

import glob
import os
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PLUGIN = os.path.join(ROOT, "plugin")
SCRIPT = os.path.join(PLUGIN, "scripts", "hive.py")
RE_LINK = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")
RE_SAME = re.compile(r"<!-- same: ([a-z-]+) -->\n(.*?)<!-- /same: \1 -->", re.S)
RE_COMMAND = re.compile(r"hive\.py>? ([a-z]+)\b")
# Named without the path of the script, as in `validate <name> --living` and `assign --living`.
RE_COMMAND_ALONE = re.compile(r"`([a-z]+) (?:<(?:name|change|ID|DELTA)|\.<name>\.hive-migrate|--(?:living|term|renew))")

# Passages that are meant to be identical, and the places that hold each.
SAME = {"delta-template": ["plugin/docs/specification-format.md", "plugin/skills/design/SKILL.md", "plugin/skills/specify/SKILL.md"]}


def documents():
    return sorted(glob.glob(os.path.join(PLUGIN, "**", "*.md"), recursive=True))


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def rel(path):
    return os.path.relpath(path, ROOT)


class Links(unittest.TestCase):
    def test_every_relative_link_resolves(self):
        broken = []
        for path in documents():
            for target, _ in RE_LINK.findall(read(path)):
                if "://" in target:
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), target))):
                    broken.append("%s -> %s" % (rel(path), target))
        self.assertEqual(broken, [])


class LinksToSpecifications(unittest.TestCase):
    """A heading of a specification ends with an ID, so its anchor changes when the name or the ID does.

    Left out: fixtures and changes, which describe a state of their own, and ideas and research, which keep what was
    found at the time.
    """

    LEFT_OUT = re.compile(r"^(?:changes|ideas|docs/research)/|(?:^|/)fixtures/|^evals/calibration/")
    TO_HEADING = re.compile(r"\]\(([^)#\s]*)#([^)\s]+)\)")

    @staticmethod
    def anchors(text):
        """The anchors of the headings, as GitHub forms them."""
        found, fence = {}, False
        for line in text.splitlines():
            if line.startswith("```"):
                fence = not fence
            m = None if fence else re.match(r"^#{1,6} (.+?)\s*$", line)
            if m:
                anchor = re.sub(r"[^\w\- ]", "", m.group(1).lower()).replace(" ", "-")
                count = found[anchor] = found.get(anchor, -1) + 1
                if count:
                    found["%s-%d" % (anchor, count)] = 0
        return set(found)

    def test_every_link_to_a_heading_in_specs_leads_there(self):
        listed = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        broken, seen = [], 0
        for path in listed.splitlines():
            full = os.path.join(ROOT, path)
            if self.LEFT_OUT.search(path) or not os.path.exists(full):
                continue
            for target, anchor in self.TO_HEADING.findall(read(full)):
                to = os.path.normpath(os.path.join(os.path.dirname(full), target)) if target else full
                if not rel(to).startswith("specs" + os.sep):
                    continue
                seen += 1
                if not os.path.exists(to) or anchor not in self.anchors(read(to)):
                    broken.append("%s -> %s#%s" % (path, target, anchor))
        self.assertGreater(seen, 0)
        self.assertEqual(broken, [], "%d of %d links" % (len(broken), seen))


class IdenticalPassages(unittest.TestCase):
    """Only passages that are explicitly marked. Shared principles may be worded differently."""

    def test_marked_passages_are_identical(self):
        found = {}
        for path in documents():
            for name, body in RE_SAME.findall(read(path)):
                found.setdefault(name, []).append((rel(path), body))
        self.assertEqual({name: [path for path, _ in places] for name, places in found.items()}, SAME)
        for name, places in found.items():
            first_path, first = places[0]
            for path, body in places[1:]:
                self.assertEqual(body, first, "'%s' differs between %s and %s" % (name, first_path, path))

    def test_every_marker_is_closed(self):
        for path in documents():
            text = read(path)
            self.assertEqual(len(re.findall(r"<!-- same: ", text)), len(RE_SAME.findall(text)), rel(path))


class ScriptCommands(unittest.TestCase):
    def test_every_command_named_in_the_instructions_exists(self):
        usage = subprocess.run([sys.executable, SCRIPT, "--help"], capture_output=True, text=True).stdout
        known = set(re.search(r"\{([a-z,]+)\}", usage).group(1).split(","))
        for path in documents():
            text = read(path)
            for command in RE_COMMAND.findall(text) + RE_COMMAND_ALONE.findall(text):
                self.assertIn(command, known, "%s names the command '%s'" % (rel(path), command))


class DeltaTemplate(unittest.TestCase):
    """What an agent writes from the template in `specify` and in `design` is what the script completes and accepts."""

    STEPS = "- **WHEN** x\n- **THEN** y"
    LIVING = ("# Rooms\n\n## Purpose\nBooking.\n\n## Requirements\n\n"
              "### Requirement: Booking\nThe system SHALL allow a booking.\n\n**Rationale:** Rooms are scarce.\n\n"
              "#### Scenario: Free\n%s\n\n#### Scenario: Taken\n%s\n\n#### Scenario: Past\n%s\n\n"
              "### Requirement: Rename me\nThe system SHALL do a.\n\n#### Scenario: A\n%s\n\n"
              "### Requirement: Remove me\nThe system SHALL do b.\n\n#### Scenario: B\n%s\n" % ((STEPS,) * 5))
    # In the order in which the placeholders stand in the template.
    FILLED = [("full new Purpose", "Booking rooms."), ("name", "Waiting list"),
              ("full requirement with its scenarios", "The system SHALL keep a list.\n\n#### Scenario: Full\n" + STEPS),
              ("existing name", "Booking"), ("full new statement", "The system SHALL allow a member a booking."),
              ("new reason", "Members pay for it."), ("name", "Guest"), ("steps", STEPS),
              ("existing name", "Free"), ("full new steps", "- **WHEN** x\n- **THEN** z"),
              ("existing name", "Taken"), ("new name", "Occupied"), ("existing name", "Past"), ("why", "It is never offered."),
              ("existing name", "Rename me"), ("new name", "Renamed"), ("existing name", "Remove me"), ("why", "Nobody uses it.")]

    def test_the_template_of_specify_for_a_product_specification(self):
        self.completed_and_fits("specify", "product/rooms.md")

    def test_the_template_of_design_for_a_technical_specification(self):
        self.completed_and_fits("design", "technical/rooms.md")

    def completed_and_fits(self, skill, path_of_the_specification):
        living, delta = "specs/" + path_of_the_specification, "changes/c/specs/" + path_of_the_specification
        text = read(os.path.join(PLUGIN, "skills", skill, "SKILL.md"))
        draft = re.search(r"<!-- same: delta-template -->\n```markdown\n(.*?)```", text, re.S).group(1)
        filled = iter(self.FILLED)

        def fill(match):
            name, value = next(filled, ("nothing is left to fill in", ""))
            self.assertRegex(match.group(1), "^%s(;|$)" % re.escape(name))
            return value
        draft = re.sub(r"<([^<>]+)>", fill, draft)
        self.assertEqual(list(filled), [], "a placeholder the test fills in is not in the template")
        with tempfile.TemporaryDirectory() as root:
            for path, content in ((living, self.LIVING), (delta, draft),
                                  ("changes/c/idea.md", "# C\n\n## Open Questions\n\nNone\n")):
                os.makedirs(os.path.dirname(os.path.join(root, path)), exist_ok=True)
                with open(os.path.join(root, path), "w", encoding="utf-8") as f:
                    f.write(content)
            for command in (["assign", "--living"], ["assign", "c"], ["validate", "c"], ["consolidate", "c"]):
                done = subprocess.run([sys.executable, SCRIPT, "--root", root] + command, capture_output=True, text=True)
                self.assertEqual(done.returncode, 0, "%s\n%s%s" % (command, done.stdout, done.stderr))
                if command == ["assign", "c"]:
                    completed = read(os.path.join(root, delta))
            result = read(os.path.join(root, living))
        self.assertEqual(len(re.findall(r"^#+ .*\[DELTA-\w{12}\]$", completed, re.M)), 10, completed)
        self.assertEqual(re.findall(r"^### Requirement: (.*) \[", result, re.M), ["Booking", "Renamed", "Waiting list"])
        self.assertEqual(re.findall(r"^#### Scenario: (.*) \[", result, re.M), ["Free", "Occupied", "Guest", "A", "Full"])
        for said in ("Booking rooms.", "allow a member a booking.", "**Rationale:** Members pay for it.", "- **THEN** z"):
            self.assertIn(said, result)


class StagedAddition(unittest.TestCase):
    """What an agent stages from the form in `migrate`, to add to an existing specification, is a unit the script
    completes, accepts, writes and then finds standing exactly."""

    STEPS = "- **WHEN** x\n- **THEN** y"
    LIVING = ("# Exports\n\n## Purpose\nHow export files are written.\n\n## Requirements\n\n"
              "### Requirement: Writer\nThe system SHALL write a file through one writer.\n\n#### Scenario: Large\n%s\n" % STEPS)
    # In the order in which the placeholders stand in the form.
    FILLED = [("full new Purpose", "How export files are written and named."), ("name", "File name"),
              ("normative statement", "name a file after its day"), ("the reason", "Files are sorted by name."),
              ("name", "Late"), ("precondition", "an export after midnight"), ("trigger", "it ends"), ("outcome", "it has the new day")]

    def run_script(self, root, *command):
        done = subprocess.run([sys.executable, SCRIPT, "--root", root] + list(command), capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, "%s\n%s%s" % (command, done.stdout, done.stderr))
        return done.stdout

    def test_the_form_of_a_delta_that_adds(self):
        text = read(os.path.join(PLUGIN, "skills", "migrate", "references", "mixed-source.md"))
        forms = [f for f in re.findall(r"```markdown\n(.*?)```", text, re.S) if "## ADDED Requirements" in f]
        self.assertEqual(len(forms), 1)
        filled = iter(self.FILLED)

        def fill(match):
            name, value = next(filled, ("nothing is left to fill in", ""))
            self.assertRegex(match.group(1), "^%s(,|$)" % re.escape(name))
            return value
        draft = re.sub(r"<([^<>]+)>", fill, forms[0])
        self.assertEqual(list(filled), [], "a placeholder the test fills in is not in the form")
        living, unit = "specs/technical/exports.md", ".docs.hive-migrate"
        with tempfile.TemporaryDirectory() as root:
            for path, content in ((living, self.LIVING), ("changes/%s/%s" % (unit, living), draft)):
                os.makedirs(os.path.dirname(os.path.join(root, path)), exist_ok=True)
                with open(os.path.join(root, path), "w", encoding="utf-8") as f:
                    f.write(content)
            self.run_script(root, "assign", "--living")
            before = read(os.path.join(root, living))
            self.run_script(root, "assign", unit)
            self.assertIn("is missing", self.run_script(root, "validate", unit))
            self.run_script(root, "consolidate", unit)
            self.assertIn("what the unit adds to it stands exactly as staged", self.run_script(root, "validate", unit))
            result = read(os.path.join(root, living))
        self.assertTrue(result.startswith(before.replace("files are written.", "files are written and named.").rstrip("\n")), result)
        self.assertEqual(re.findall(r"^### Requirement: (.*) \[", result, re.M), ["Writer", "File name"])
        for said in ("**Rationale:** Files are sorted by name.", "- **GIVEN** an export after midnight"):
            self.assertIn(said, result)


class Skills(unittest.TestCase):
    def test_sizes_are_reported(self):
        """Reported, not limited. That a coding agent cuts a skill at 20,000 characters is not verified."""
        sizes = sorted((os.path.getsize(p), rel(p)) for p in glob.glob(os.path.join(PLUGIN, "skills", "*", "SKILL.md")))
        print("\nlargest skill files: " + ", ".join("%s %d bytes" % (p.split(os.sep)[-2], s) for s, p in sizes[-3:]))
        self.assertTrue(sizes)


# Skills in the new shape (D69 to D72): the definitions read at the start, the number of steps, and the
# budget in bytes for what is read before the first action: the skill and those definitions. A budget is
# raised on purpose, here, and never by itself. The previous shape read 86,000 to 124,000 bytes.
NEW_SHAPE = {
    "specify": {"start": ("priya", "cora", "tilda"), "steps": 5, "budget": 39400},
    "design": {"start": ("anders", "diego", "tilda"), "steps": 4, "budget": 33100},
    "plan": {"start": ("diego", "tilda"), "steps": 4, "budget": 23500},
    "explore": {"start": ("priya", "cora"), "steps": 0, "budget": 21500},
    "implement": {"start": ("diego",), "steps": 3, "budget": 22500},
    "fix": {"start": ("diego", "tilda"), "steps": 5, "budget": 21200},
    # No lead: nobody is read at the start, and no sides are stated.
    "close": {"start": (), "steps": 0, "budget": 22500},
    "review": {"start": (), "steps": 0, "budget": 20400},
    "improve": {"start": (), "steps": 0, "budget": 13100},
    "next": {"start": (), "steps": 0, "budget": 14200},
    "bootstrap": {"start": ("priya", "diego", "tilda"), "steps": 0, "budget": 29000},
    "migrate": {"start": (), "steps": 0, "budget": 21400},
    "upgrade": {"start": (), "steps": 0, "budget": 13500},
}
PERSONAS = os.path.join(PLUGIN, "docs", "personas")
RE_STEP = re.compile(r"\n## (?=\d\. )")


class NewShape(unittest.TestCase):
    """Complete for the usual path, the personas working on what is put to the user, a footprint that is kept."""

    def each(self):
        for name, shape in NEW_SHAPE.items():
            path = os.path.join(PLUGIN, "skills", name, "SKILL.md")
            with self.subTest(skill=name):
                yield name, shape, path, read(path)

    def test_only_the_lead_and_the_usual_colleagues_are_read_at_the_start(self):
        for name, shape, path, text in self.each():
            self.assertNotIn("## Read first", text)
            start = {"../../docs/personas/%s.md" % p for p in shape["start"]}
            now = [line for line in text.splitlines() if re.search(r"definitions? now, in full", line)]
            self.assertEqual({t for line in now for t, _ in RE_LINK.findall(line)}, start)
            who = text.split("## Who is working")[1].split("\n## ")[0]
            others = {t for t, _ in RE_LINK.findall(who)} - start
            self.assertTrue(all(t.startswith("../../docs/personas/") for t in others), others)

    def test_who_works_and_who_decides_stand_first(self):
        # What a coding agent keeps of a skill after a compaction is its beginning.
        for name, shape, path, text in self.each():
            sections = re.findall(r"^## (.+)$", text, re.M)
            self.assertEqual(sections[:2], ["Who is working", "What holds throughout"])

    def test_the_sides_are_stated_once(self):
        for name, shape, path, text in self.each():
            self.assertEqual(text.count("| Side | Asks | Can change |"), 1 if shape["start"] else 0)

    def test_no_persona_is_described_a_second_time(self):
        # D70: one description per persona. A skill links the definitions and copies no sentence of them.
        for name, shape, path, text in self.each():
            for persona in sorted(os.listdir(PERSONAS)):
                for sentence in re.split(r"(?<=[.?!])\s+", read(os.path.join(PERSONAS, persona))):
                    if len(sentence.split()) >= 8:
                        self.assertNotIn(sentence.strip(), text, persona)

    def test_steps_end_on_a_criterion(self):
        for name, shape, path, text in self.each():
            steps = RE_STEP.split(text)[1:]
            self.assertEqual(len(steps), shape["steps"])
            for step in steps[:4]:
                self.assertIn("**Done when**", step, step.splitlines()[0])
            self.assertIn("\n## Complete\n", text)
            self.assertIn("\n## When the session stops early\n", text)

    def test_references_exist_and_are_named_in_the_skill(self):
        for name, shape, path, text in self.each():
            folder = os.path.join(os.path.dirname(path), "references")
            for reference in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
                self.assertIn("references/" + reference, text)

    def test_what_is_read_before_the_first_action_stays_within_its_budget(self):
        print()
        for name, shape, path, text in self.each():
            size = os.path.getsize(path) + sum(os.path.getsize(os.path.join(PERSONAS, p + ".md")) for p in shape["start"])
            print("%s: %d bytes before the first action (skill %d), budget %d" % (name, size, os.path.getsize(path), shape["budget"]))
            self.assertLessEqual(size, shape["budget"])


RE_OVERVIEW = re.compile(r"`(?:python3 <path to hive\.py> )?overview\b[^`\n]*`")


class RequirementsThatApply(unittest.TestCase):
    """Each skill whose result has to agree with living requirements says how they are found.

    `upgrade` converts the format of files and looks for none. That a skill names the command shows only that the
    sentence is there, not that an agent goes by it.
    """

    def test_every_skill_that_has_to_find_them_names_the_overview(self):
        for name in NEW_SHAPE:
            if name == "upgrade":
                continue
            with self.subTest(skill=name):
                named = RE_OVERVIEW.search(read(os.path.join(PLUGIN, "skills", name, "SKILL.md")))
                self.assertIsNotNone(named, "%s does not name the command `overview`" % name)


RE_LEAD = re.compile(r"^\*\*([A-Z][a-z]+) \(([^)]+)\) leads\b", re.M)
RE_METADATA_LEAD = re.compile(r"^metadata:\n(?:  .*\n)*?  hive-lead: (.*)\n", re.M)


class Lead(unittest.TestCase):
    """The lead is stated twice, for two readers: the sentence for the model, the metadata for integrations."""

    def test_the_metadata_names_the_persona_who_leads(self):
        led = []
        for path in sorted(glob.glob(os.path.join(PLUGIN, "skills", "*", "SKILL.md"))):
            with self.subTest(skill=rel(path)):
                _, frontmatter, body = re.split(r"^---\n", read(path), maxsplit=2, flags=re.M)
                sentence = RE_LEAD.findall(body)
                self.assertEqual(RE_METADATA_LEAD.findall(frontmatter), [name for name, _ in sentence])
                self.assertEqual(frontmatter.count("hive-lead"), len(sentence))
                for name, role in sentence:
                    led.append(name)
                    definition = read(os.path.join(PERSONAS, name.lower() + ".md"))
                    self.assertTrue(definition.startswith("# %s\n\n**Role:** %s\n" % (name, role)), name)
        self.assertEqual(len(led), 7)


class Specify(unittest.TestCase):
    def test_the_three_sides_are_used_in_two_steps(self):
        # D71: the working method is in "Who is working"; steps 2 and 5 apply it and do not restate it.
        steps = RE_STEP.split(read(os.path.join(PLUGIN, "skills", "specify", "SKILL.md")))[1:]
        for number in (2, 5):
            self.assertIn("the three sides", steps[number - 1], "step %d" % number)


if __name__ == "__main__":
    unittest.main()
