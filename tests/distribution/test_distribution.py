"""Tier 1 of the distribution verification that needs no coding agent, and the version check (D62, D74).

Run with: python3 -m unittest discover tests/distribution

The version check: the newest version section of CHANGELOG.md is the version released last or about to be.
If its tag does not exist yet, the commit is a release: both plugin manifests carry that version, it is
higher than every tag reachable from the commit, and an [Unreleased] section above it holds no entries. If
its tag exists, the manifests carry that version. Without any version section (before the first release),
the manifests only have to agree. Needs the tags: a clone with fetch-depth 0, or `git fetch --tags`.
"""

import json
import os
import re
import subprocess
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PLUGIN = os.path.join(ROOT, "plugin")
RE_LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
MANIFESTS = ("plugin/.claude-plugin/plugin.json", "plugin/.codex-plugin/plugin.json")
RE_HEADING = re.compile(r"^## \[([^\]]+)\](.*)$", re.M)
RE_VERSION = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
RE_DATE = re.compile(r"^ - \d{4}-\d{2}-\d{2}$")


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def key(version):
    return tuple(int(n) for n in RE_VERSION.match(version).groups())


def sections(text):
    """[(name, rest of the heading line, body)] in the order of the file."""
    found = list(RE_HEADING.finditer(text))
    result = []
    for i, m in enumerate(found):
        end = found[i + 1].start() if i + 1 < len(found) else len(text)
        body = text[m.end():end]
        # Link references at the end of the file belong to no section.
        body = re.split(r"^\[[^\]]+\]: ", body, flags=re.M)[0]
        result.append((m.group(1), m.group(2), body.strip("\n")))
    return result


def tags(reachable=False):
    """Release versions that have a tag, optionally only those reachable from HEAD."""
    out = subprocess.run(["git", "tag", "--list", "v*"] + (["--merged", "HEAD"] if reachable else []),
                         cwd=ROOT, check=True, capture_output=True, text=True).stdout
    return [t[1:] for t in out.split() if RE_VERSION.match(t[1:])]


def release_state(changelog=None, manifests=None, all_tags=None, reachable_tags=None):
    """(version to release or None, description, errors). The arguments replace the repository in tests."""
    if changelog is None:
        changelog = read("CHANGELOG.md")
    if manifests is None:
        manifests = {p: json.loads(read(p)).get("version") for p in MANIFESTS}
    if all_tags is None:
        all_tags = tags()
    if reachable_tags is None:
        reachable_tags = tags(reachable=True)

    errors = []
    versions = set(manifests.values())
    if len(versions) != 1:
        errors.append("the plugin manifests disagree: " + ", ".join("%s %s" % kv for kv in sorted(manifests.items())))
    manifest = sorted(versions, key=str)[0] if versions else None

    found = sections(changelog)
    released = []
    for name, rest, _ in found:
        if name == "Unreleased":
            continue
        if not RE_VERSION.match(name) or not RE_DATE.match(rest):
            errors.append("changelog heading '## [%s]%s' is not '## [X.Y.Z] - YYYY-MM-DD'" % (name, rest))
            continue
        released.append(name)
    if [key(v) for v in released] != sorted((key(v) for v in released), reverse=True) or len(set(released)) != len(released):
        errors.append("the changelog's version sections are not in strictly descending order")

    if not released:
        if reachable_tags:
            errors.append("tag v%s exists, but the changelog has no version section" % max(reachable_tags, key=key))
        return None, "no release: the changelog has no version section yet", errors

    newest = released[0]
    if newest in all_tags:
        if manifest != newest:
            errors.append("the manifests carry %s, but the newest released version is %s" % (manifest, newest))
        return None, "no release: %s is tagged" % newest, errors

    if manifest != newest:
        errors.append("the changelog releases %s, but the manifests carry %s" % (newest, manifest))
    higher = [t for t in reachable_tags if key(t) >= key(newest)]
    if higher:
        errors.append("%s is not higher than the existing tag v%s" % (newest, max(higher, key=key)))
    for name, _, body in found:
        if name == newest:
            break
        if name == "Unreleased" and body.strip():
            errors.append("the [Unreleased] section above %s still holds entries" % newest)
    return newest, "release %s, not tagged yet" % newest, errors


def plugin_files():
    """The files under plugin/ that Git tracks: what users install. Untracked files, such as the bytecode
    cache that importing plugin/scripts/hive.py leaves in CI, never reach them and are not checked."""
    out = subprocess.run(["git", "ls-files", "-z", "--", "plugin"], cwd=ROOT, check=True,
                         capture_output=True, text=True).stdout
    return sorted(f for f in out.split("\0") if f)


def tracked_files():
    """Every file Git tracks: installing Hive downloads the whole repository."""
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True, text=True).stdout
    return sorted(f for f in out.split("\0") if f)


# A home folder of a named user, and the temporary folders macOS and Claude Code make for one user. The documented
# placeholder `you`, a placeholder in <...>, $... or %...%, macOS's `Shared` folder and a folder named without the
# part that identifies a user (`/var/folders`, `/tmp/log`) are no personal paths.
RE_HOME = re.compile(r"(?<![\w.])(?:/Users/|/home/|\b[A-Za-z]:\\Users\\)([^/\\\s`'\"<>()\[\]{}*,;:|]+)")
HOME_PLACEHOLDERS = ("you", "Shared")
RE_TEMPORARY = re.compile(r"(?<![\w.])(?:/private)?(?:/var/folders/[^/\s`'\"]{2}/[^/\s`'\"]+|/tmp/claude-\d+)")


def personal_paths(text):
    """The paths in text that name a folder of one user's machine."""
    found = [m.group(0) for m in RE_HOME.finditer(text)
             if m.group(1) not in HOME_PLACEHOLDERS and not m.group(1).startswith(("$", "%"))]
    return found + [m.group(0) for m in RE_TEMPORARY.finditer(text)]


class Tier1(unittest.TestCase):
    def test_every_relative_link_resolves_inside_the_plugin(self):
        root = os.path.realpath(PLUGIN)
        tracked = set(plugin_files())
        broken = []
        for path in (f for f in tracked if f.endswith(".md")):
            for target in RE_LINK.findall(read(path)):
                if "://" in target:
                    continue
                p = os.path.realpath(os.path.join(ROOT, os.path.dirname(path), target))
                if not (p.startswith(root + os.sep) and os.path.relpath(p, ROOT) in tracked):
                    broken.append("%s -> %s" % (path, target))
        self.assertEqual(broken, [])

    def test_nothing_refers_to_internal_resources_or_former_names(self):
        internal = re.compile(r"docs/design|docs/research|evals/|Hive-Framework-Description|\bD[0-9]{1,3}\b|DIST-")
        # hive-lead is the key of the lead in a skill's metadata, not a skill's former name.
        former = re.compile(r"hive-(?!lead: )[a-z]+")
        allowed = re.compile(r"hive-(<skill-name>|[a-z]+)\.log\.md|# Session log: hive-")
        # The directory in which `migrate` stages: changes/.<name>.hive-migrate/. Taken out, so that a former name
        # beside it in the same line is still found.
        staging = re.compile(r"\.hive-migrate\b(?!\.log)")
        found = []
        for path in plugin_files():
            for n, line in enumerate(read(path).splitlines(), 1):
                if internal.search(line) or (former.search(staging.sub("", line)) and not allowed.search(line)):
                    found.append("%s:%d: %s" % (path, n, line.strip()[:100]))
        self.assertEqual(found, [])

    def test_skill_name_equals_directory_name(self):
        skills = [f for f in plugin_files() if re.match(r"^plugin/skills/[^/]+/SKILL\.md$", f)]
        mismatched = [f for f in skills
                      if not re.search(r"^name: %s$" % re.escape(f.split("/")[2]), read(f), re.M)]
        self.assertEqual(mismatched, [])

    def test_the_plugin_holds_its_runtime_resources_and_nothing_else(self):
        files = plugin_files()
        self.assertEqual(sorted(set(f.split("/")[1] for f in files)),
                         [".claude-plugin", ".codex-plugin", "LICENSE", "claude-code", "docs", "scripts", "skills"])
        self.assertEqual(len([f for f in files if re.match(r"^plugin/skills/[^/]+/SKILL\.md$", f)]), 12)
        self.assertEqual(len(set(f.split("/")[2] for f in files if f.startswith("plugin/skills/"))), 12)
        self.assertEqual([f for f in files if f.split("/")[1] in (".claude-plugin", ".codex-plugin")],
                         ["plugin/.claude-plugin/plugin.json", "plugin/.codex-plugin/plugin.json"])

    def test_only_claude_code_loads_the_presentation_module(self):
        # Codex loads hooks/hooks.json of a plugin by default, also when its manifest names no hooks.
        self.assertFalse(os.path.exists(os.path.join(PLUGIN, "hooks")), "plugin/hooks/ would be loaded by Codex")
        claude, codex = (json.loads(read(path)) for path in MANIFESTS)
        self.assertEqual(claude["hooks"], "./claude-code/hooks.json")
        self.assertNotIn("hooks", codex)
        self.assertNotIn("claude-code", json.dumps(codex))
        self.assertEqual([f for f in plugin_files() if f.startswith("plugin/claude-code/") and ".test." in f], [])

    def test_manifests_and_marketplace_name_the_plugin_directory(self):
        marketplace = json.loads(read(".claude-plugin/marketplace.json"))
        self.assertEqual([(p["name"], p["source"]) for p in marketplace["plugins"]], [("hive", "./plugin")])
        for path in MANIFESTS:
            self.assertEqual(json.loads(read(path))["name"], "hive", path)

    def test_license_is_current(self):
        self.assertEqual(read("plugin/LICENSE"), read("LICENSE"))

    def test_the_versions_are_consistent(self):
        _, description, errors = release_state()
        print("\n" + description)
        self.assertEqual(errors, [])


class PersonalPaths(unittest.TestCase):
    """No tracked file names a folder of the maintainer's machine (D109, D111)."""

    def test_no_tracked_file_names_a_folder_of_one_users_machine(self):
        found = []
        this_file = os.path.relpath(os.path.abspath(__file__), ROOT)
        for path in tracked_files():
            if path == this_file:
                continue                    # holds the examples below on purpose
            try:
                with open(os.path.join(ROOT, path), "rb") as f:
                    data = f.read()
            except OSError:
                continue                    # tracked, but deleted in the working tree
            if b"\0" in data:
                continue                    # binary
            for number, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
                found += ["%s:%d: %s" % (path, number, p) for p in personal_paths(line)]
        self.assertEqual(found, [])

    def test_personal_paths_are_found(self):
        for text in ("/Users/alice/projects/hive", "read `/Users/alice/.claude/settings.json`",
                     "Read(//Users/alice/.claude/plugins/**)", "/home/bob/hive/tests", "/home/bob",
                     r"C:\Users\carol\hive", "copied to /Users/alice.smith/x",
                     "/var/folders/zz/zyxvpxvq6csfxvn_n0000000000000/T/tmpab12", "/private/var/folders/7q/x1y2/T/",
                     "/private/tmp/claude-501/s/123/scratchpad/plant.py", "/tmp/claude-501/x"):
            with self.subTest(text=text):
                self.assertNotEqual(personal_paths(text), [])

    def test_placeholders_generic_and_technical_references_are_not(self):
        for text in ("Read(//Users/you/.claude/plugins/cache/hive/hive/**)", "Replace `/Users/you` with your home",
                     "/Users/<name>/.claude", "/home/$USER/.claude", r"C:\Users\%USERNAME%\hive", "/Users/Shared/x",
                     "a link such as `../hive-baseline-verdicts/`", "src/home/page.js", "./home/x", "docs/Users/x",
                     "under /var/folders, which `chflags` cleared", "`npm test > /tmp/log; echo done`",
                     "the `/Users/` folder", "/tmp/claude", "https://example.com/home/bob/"):
            with self.subTest(text=text):
                self.assertEqual(personal_paths(text), [])


UNRELEASED ="# Changelog\n\n## [Unreleased]\n\n- Something new.\n"
RELEASED = "# Changelog\n\n## [0.2.0] - 2026-12-20\n\n- Something new.\n\n## [0.1.0] - 2026-12-15\n\n- First.\n"


def state(changelog, manifest="0.2.0", tags=("0.1.0",), reachable=None):
    return release_state(changelog, {"a": manifest, "b": manifest}, list(tags),
                         list(tags if reachable is None else reachable))


class VersionCheck(unittest.TestCase):
    def test_before_the_first_release_nothing_is_released(self):
        self.assertEqual(state(UNRELEASED, "0.1.0", ())[0::2], (None, []))

    def test_a_new_version_section_is_a_release(self):
        self.assertEqual(state(RELEASED)[0::2], ("0.2.0", []))

    def test_the_first_release(self):
        first = "# Changelog\n\n## [0.1.0] - 2026-12-15\n\n- First.\n"
        self.assertEqual(state(first, "0.1.0", ())[0::2], ("0.1.0", []))

    def test_a_tagged_newest_version_is_no_release(self):
        self.assertEqual(state(UNRELEASED + RELEASED[12:], tags=("0.1.0", "0.2.0"))[0::2], (None, []))

    def test_manifests_must_carry_the_released_version(self):
        self.assertIn("the changelog releases 0.2.0, but the manifests carry 0.1.0",
                      state(RELEASED, manifest="0.1.0")[2])

    def test_manifests_must_agree(self):
        errors = release_state(RELEASED, {"a": "0.2.0", "b": "0.1.0"}, ["0.1.0"], ["0.1.0"])[2]
        self.assertTrue(any("disagree" in e for e in errors), errors)

    def test_between_releases_manifests_stay_at_the_last_release(self):
        between = UNRELEASED + RELEASED[12:]
        self.assertEqual(state(between, "0.2.0", ("0.1.0", "0.2.0"))[2], [])
        self.assertTrue(state(between, "0.3.0", ("0.1.0", "0.2.0"))[2])

    def test_the_version_must_be_higher_than_every_reachable_tag(self):
        errors = state(RELEASED, tags=("0.1.0", "0.3.0"))[2]
        self.assertIn("0.2.0 is not higher than the existing tag v0.3.0", errors)

    def test_a_maintenance_release_ignores_tags_of_other_lines(self):
        fix = "# Changelog\n\n## [0.1.1] - 2026-12-21\n\n- Fix.\n\n## [0.1.0] - 2026-12-15\n\n- First.\n"
        self.assertEqual(state(fix, "0.1.1", ("0.1.0", "0.2.0"), ("0.1.0",))[0::2], ("0.1.1", []))

    def test_unreleased_entries_above_a_release_are_refused(self):
        errors = state(UNRELEASED + RELEASED[12:])[2]
        self.assertIn("the [Unreleased] section above 0.2.0 still holds entries", errors)

    def test_an_empty_unreleased_section_is_allowed(self):
        self.assertEqual(state("# Changelog\n\n## [Unreleased]\n\n" + RELEASED[12:])[0::2], ("0.2.0", []))

    def test_a_heading_without_date_is_refused(self):
        self.assertTrue(state("# Changelog\n\n## [0.2.0]\n\n- New.\n")[2])

    def test_a_tag_without_a_version_section_is_refused(self):
        self.assertTrue(state(UNRELEASED, "0.1.0", ("0.1.0",))[2])


if __name__ == "__main__":
    unittest.main()
