"""Checks of what this repository keeps for writing Hive's instructions, outside plugin/, that need no agent.

They read the files on the disk and not through Git, so that a new file is checked before it is staged.

Run with: python3 -m unittest discover tests/instructions
"""

import os
import re
import tempfile
import unittest

import test_plugin

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
NOTICES = os.path.join(ROOT, "THIRD-PARTY-NOTICES.md")
STANDARD = os.path.join(ROOT, "docs", "authoring-standard.md")
GUIDANCE = os.path.join(ROOT, "docs", "authoring-guidance.md")
SKILL = os.path.join(ROOT, ".agents", "skills", "skill-authoring")
LINK = os.path.join(ROOT, ".claude", "skills", "skill-authoring")
RE_LINK = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def broken_links(path):
    """The relative links of a file that lead to nothing on the disk."""
    targets = [t for t, _ in RE_LINK.findall(read(path)) if "://" not in t]
    return [t for t in targets if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), t)))]


class Standard(unittest.TestCase):
    """The short criteria and the guidance behind them. Whether a passage defines a rule a second time is left to reading."""

    def test_every_relative_link_resolves(self):
        for path in (STANDARD, GUIDANCE):
            self.assertEqual(broken_links(path), [], os.path.relpath(path, ROOT))

    def test_every_pointer_into_the_guidance_reaches_its_heading(self):
        pointers = re.findall(r"\]\(authoring-guidance\.md#([^)\s]+)\)", read(STANDARD))
        self.assertTrue(pointers)
        self.assertEqual(sorted(set(pointers) - test_plugin.LinksToSpecifications.anchors(read(GUIDANCE))), [])

    def test_every_section_of_the_guidance_is_reached_from_the_criteria(self):
        pointers = set(re.findall(r"\]\(authoring-guidance\.md#([^)\s]+)\)", read(STANDARD)))
        sections = {a for a in test_plugin.LinksToSpecifications.anchors("\n".join(re.findall(r"^## .+$", read(GUIDANCE), re.M)))}
        self.assertEqual(sorted(sections - pointers), [])


class Routes(unittest.TestCase):
    """AGENTS.md sends an author to the standard and a request for an improvement to the capability."""

    def test_every_relative_link_of_agents_md_resolves(self):
        self.assertEqual(broken_links(os.path.join(ROOT, "AGENTS.md")), [])


class SkillAuthoring(unittest.TestCase):
    """The capability under .agents/skills/: one folder for every coding agent, and nothing of it in the plugin."""

    def files(self):
        return sorted(os.path.join(folder, name) for folder, _, names in os.walk(SKILL) for name in names)

    def test_the_frontmatter_holds_the_name_of_the_folder_and_a_description_only(self):
        _, frontmatter, body = re.split(r"^---\n", read(os.path.join(SKILL, "SKILL.md")), maxsplit=2, flags=re.M)
        fields = dict(line.split(": ", 1) for line in frontmatter.splitlines())
        self.assertEqual(sorted(fields), ["description", "name"])
        self.assertEqual(fields["name"], os.path.basename(SKILL))
        self.assertTrue(fields["description"].strip() and body.strip())

    def test_the_folder_has_no_plugin_manifest(self):
        self.assertEqual([f for f in self.files() if re.search(r"\.[a-z]+-plugin$", os.path.dirname(f))
                          or os.path.basename(f) == "plugin.json"], [])

    def test_every_reference_exists_and_is_named_in_the_entry(self):
        named = set(re.findall(r"\]\((references/[^)#\s]+)\)", read(os.path.join(SKILL, "SKILL.md"))))
        held = {os.path.relpath(f, SKILL).replace(os.sep, "/") for f in self.files()} - {"SKILL.md"}
        self.assertEqual(named, held)

    def test_every_relative_link_resolves(self):
        for path in self.files():
            self.assertEqual(broken_links(path), [], os.path.relpath(path, ROOT))

    def test_claude_code_reaches_it_through_a_relative_link(self):
        self.assertTrue(os.path.islink(LINK))
        self.assertFalse(os.path.isabs(os.readlink(LINK)))
        self.assertEqual(os.path.realpath(LINK), os.path.realpath(SKILL))
        self.assertTrue(os.path.isfile(os.path.join(LINK, "SKILL.md")))

    @staticmethod
    def named_in(plugin):
        found = []
        for folder, _, names in os.walk(plugin):
            for name in (n for n in names if not n.endswith(".pyc")):
                with open(os.path.join(folder, name), "rb") as f:
                    data = f.read()
                if b"skill-authoring" in data or b".agents/" in data:
                    found.append(os.path.relpath(os.path.join(folder, name), plugin))
        return found

    def test_nothing_in_the_plugin_names_it(self):
        self.assertEqual(self.named_in(test_plugin.PLUGIN), [])

    def test_a_mention_in_the_plugin_is_found(self):
        with tempfile.TemporaryDirectory() as plugin:
            os.makedirs(os.path.join(plugin, "skills", "x"))
            for name, text in (("SKILL.md", "Use skill-authoring."), ("a.md", "See .agents/skills."), ("b.md", "Nothing.")):
                with open(os.path.join(plugin, "skills", "x", name), "w", encoding="utf-8") as f:
                    f.write(text)
            self.assertEqual(sorted(self.named_in(plugin)), [os.path.join("skills", "x", n) for n in ("SKILL.md", "a.md")])


class OriginRecord(unittest.TestCase):
    """That a file with adapted material has an entry cannot be checked here: it stays with whoever adapts."""

    def test_every_hive_file_the_record_names_exists(self):
        record = read(NOTICES).split("\n## Origin record\n")[1]
        named = re.findall(r"^\| \[[^\]]+\]\(([^)#\s]+)\) \|", record, re.M)
        rows = [line for line in record.splitlines() if line.startswith("| ") and not re.match(r"\| (?:Hive file|---) ", line)]
        self.assertTrue(named)
        self.assertEqual(len(named), len(rows), "an entry does not begin with a link to its Hive file")
        self.assertEqual([f for f in named if not os.path.isfile(os.path.join(ROOT, f))], [])


if __name__ == "__main__":
    unittest.main()
