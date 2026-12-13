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
SAME = {"idea-template": 2, "delta-template": 2}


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


class Specify(unittest.TestCase):
    """The skill in the new shape: complete for its usual path, references read where a step names them."""

    def setUp(self):
        self.path = os.path.join(PLUGIN, "skills", "specify", "SKILL.md")
        self.text = read(self.path)

    def test_only_the_lead_and_her_colleagues_are_read_before_the_first_step(self):
        self.assertNotIn("## Read first", self.text)
        before_first_step = self.text.split("## 1. Look")[0]
        targets = {t for t, _ in RE_LINK.findall(before_first_step)}
        at_the_start = {"../../docs/personas/priya.md",                             # the lead (D70)
                        "../../docs/personas/cora.md", "../../docs/personas/tilda.md"}  # her usual colleagues (D71)
        now = next(line for line in before_first_step.splitlines() if "Read the three definitions now" in line)
        self.assertEqual({t for t, _ in RE_LINK.findall(now)}, at_the_start)
        allowed = at_the_start | {
                   "../../scripts/hive.py", "../../docs/specification-format.md",   # the script and its fallback
                   "references/ideas.md", "references/reopened.md",                 # named for a rare path
                   "../../docs/personas/anders.md", "../../docs/personas/diego.md"}  # read when that persona contributes
        self.assertEqual(targets - allowed, set())

    def test_no_persona_is_described_a_second_time(self):
        # D70: one description per persona. The skill links the definitions and copies no sentence of them.
        folder = os.path.join(PLUGIN, "docs", "personas")
        for name in sorted(os.listdir(folder)):
            for sentence in re.split(r"(?<=[.?!])\s+", read(os.path.join(folder, name))):
                if len(sentence.split()) >= 8:
                    self.assertNotIn(sentence.strip(), self.text, name)

    def test_the_three_sides_are_stated_once_and_used_in_two_steps(self):
        # D71: the working method is in "Who is working"; steps 2 and 5 apply it and do not restate it.
        self.assertEqual(self.text.count("| Side | Asks | Can change |"), 1)
        steps = re.split(r"\n## (?=\d\. )", self.text)[1:]
        for number in (2, 5):
            self.assertIn("the three sides", steps[number - 1], "step %d" % number)

    def test_steps_end_on_a_criterion(self):
        steps = re.split(r"\n## (?=\d\. )", self.text)[1:]
        self.assertEqual(len(steps), 5)
        for step in steps[:4]:
            self.assertIn("**Done when**", step, step.splitlines()[0])

    def test_references_exist_and_are_named_in_the_skill(self):
        folder = os.path.join(os.path.dirname(self.path), "references")
        for name in sorted(os.listdir(folder)):
            self.assertIn("references/" + name, self.text)

    def test_size_is_reported(self):
        words = len(self.text.split())
        print("\nspecify/SKILL.md: %d words, %d bytes" % (words, os.path.getsize(self.path)))
        self.assertGreater(words, 0)


if __name__ == "__main__":
    unittest.main()
