"""The presentation module of plugin/claude-code/, checked by Claude Code itself.

Run with: python3 -m unittest discover tests/presentation

Runs `claude plugin validate` and `claude plugin test` on a temporary copy of plugin/ that the tests in kit/
are added to, so that no test file is distributed. The test kit draws through Claude Code's own rules for each
surface, but it paints nothing: how it looks is checked in a session. Makes no model request.

recorded-replies.json holds the 77 replies of Hive's recorded persona runs, as the model wrote them.

Skipped where `claude` is not installed, as in CI. A release needs a run that was not skipped.
"""

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.abspath(os.path.join(HERE, "..", "..", "plugin"))


def plugin_files():
    """Path in the plugin -> text, for the files the module reads. The kit has no file system of its own."""
    files = {}
    for folder in ("docs/personas", "skills"):
        for base, _, names in os.walk(os.path.join(PLUGIN, folder)):
            for name in names:
                if name.endswith(".md"):
                    path = os.path.join(base, name)
                    with open(path, encoding="utf-8") as f:
                        files[os.path.relpath(path, PLUGIN).replace(os.sep, "/")] = f.read()
    return files


@unittest.skipUnless(shutil.which("claude"), "claude is not installed; the presentation module was NOT checked")
class Presentation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.mkdtemp(prefix="hive-presentation-")
        cls.addClassCleanup(shutil.rmtree, cls.folder)
        cls.copy = os.path.join(cls.folder, "plugin")
        shutil.copytree(PLUGIN, cls.copy, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(os.path.join(HERE, "kit"), os.path.join(cls.copy, "tests"))
        with open(os.path.join(HERE, "recorded-replies.json"), encoding="utf-8") as f:
            replies = json.load(f)
        cls.write("plugin-files.ts", "FILES: Readonly<Record<string, string>>", plugin_files())
        cls.write("recorded-replies.ts", "REPLIES: readonly string[]", replies)

    @classmethod
    def write(cls, name, declaration, value):
        with open(os.path.join(cls.copy, "tests", name), "w", encoding="utf-8") as f:
            f.write("export const %s = %s\n" % (declaration, json.dumps(value)))

    def claude(self, *arguments):
        run = subprocess.run(["claude", "plugin", *arguments], cwd=self.folder, capture_output=True, text=True, timeout=300)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        return run.stdout + run.stderr

    def test_the_module_is_valid(self):
        self.assertIn("modules: claude-code/register.tsx", self.claude("validate", self.copy))

    def test_the_kit_tests_pass(self):
        output = self.claude("test", self.copy)
        passed = sum(int(n) for n in re.findall(r"(\d+) pass", output))
        print("\n%d kit tests passed" % passed)
        self.assertGreater(passed, 0, output)


if __name__ == "__main__":
    unittest.main()
