"""Checks of the instructions in plugin/ that need no agent.

Run with: python3 -m unittest discover tests/instructions
"""

import glob
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PLUGIN = os.path.join(ROOT, "plugin")
SCRIPT = os.path.join(PLUGIN, "scripts", "hive.py")
RE_LINK = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")
RE_SAME = re.compile(r"<!-- same: ([a-z-]+) -->\n(.*?)<!-- /same: \1 -->", re.S)
RE_COMMAND = re.compile(r"hive\.py>? ([a-z]+)\b")

# Passages that are meant to be identical, and how many places hold each.
SAME = {"delta-template": 2}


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


class IdenticalPassages(unittest.TestCase):
    """Only passages that are explicitly marked. Shared principles may be worded differently."""

    def test_marked_passages_are_identical(self):
        found = {}
        for path in documents():
            for name, body in RE_SAME.findall(read(path)):
                found.setdefault(name, []).append((rel(path), body))
        self.assertEqual({name: len(places) for name, places in found.items()}, SAME)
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
            for command in RE_COMMAND.findall(read(path)):
                self.assertIn(command, known, "%s names the command '%s'" % (rel(path), command))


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
    "specify": {"start": ("priya", "cora", "tilda"), "steps": 5, "budget": 30200},
    "design": {"start": ("anders", "diego", "tilda"), "steps": 4, "budget": 29700},
    "plan": {"start": ("diego", "tilda"), "steps": 4, "budget": 21500},
    "explore": {"start": ("priya", "cora"), "steps": 0, "budget": 19400},
    "implement": {"start": ("diego",), "steps": 3, "budget": 18900},
    "fix": {"start": ("diego", "tilda"), "steps": 5, "budget": 19900},
    # No lead: nobody is read at the start, and no sides are stated.
    "close": {"start": (), "steps": 0, "budget": 21000},
    "review": {"start": (), "steps": 0, "budget": 19200},
    "improve": {"start": (), "steps": 0, "budget": 13100},
    "next": {"start": (), "steps": 0, "budget": 14200},
    "bootstrap": {"start": ("priya", "diego", "tilda"), "steps": 0, "budget": 26900},
    "migrate": {"start": (), "steps": 0, "budget": 20800},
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
