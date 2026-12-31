"""Every case of the catalogs can be set up: the verification of D109 that stays in the repository.

Each case is set up with `run.py setup` as the maintainer does, with the real protection of files where the system
offers it (macOS) and its test double elsewhere. The capabilities of the machine come from the double, because they
belong to the machine, not to the case. No model is called.
"""

import io
import os
import re
import shutil
import stat
import tempfile
import unittest
from unittest.mock import patch

from evals import run  # noqa: I001 (puts evals/ on the path that checks needs)
from evals import checks
from synthetic import MACHINE, copy_catalogs, edit_case, protection

REAL_PROTECTION = hasattr(os, "chflags") and hasattr(stat, "UF_IMMUTABLE")


def outside_both_collections(project):
    """The specifications and deltas of a project, staged migration units included, that stand neither below
    `product/` nor below `technical/`. A check that such a file is unchanged would pass at a path where none is."""
    return sorted(p for p in checks.files(project)
                  if re.match(r"(?:changes/[^/]+/)?specs/(?!(?:product|technical)/.)", p))


def set_up_every_case(test):
    """Set up each case in a fresh folder of runs; what was refused or failed, by case, and the specifications outside
    both collections, by case. Every protection set at setup is lifted again, so the folder can be removed."""
    runs = tempfile.mkdtemp()
    test.addCleanup(shutil.rmtree, runs, True)
    failed, misplaced, count = {}, {}, 0
    with patch.dict(os.environ, HIVE_EVAL_RUNS=runs), patch.object(run, "machine", lambda env: dict(MACHINE)), \
            patch.object(run, "protection", run.protection if REAL_PROTECTION else protection):
        for number, case in enumerate(run.cases()):
            count += 1
            name = "c%03d" % number
            argv = ["run.py", "setup", name, case.skill, case.entry["id"]]
            try:
                with patch("sys.argv", argv), patch("sys.stdout", io.StringIO()):
                    run.main()
            except SystemExit as refused:
                failed["%s/%s" % (case.skill, case.entry["id"])] = str(refused)
            except Exception as error:          # noqa: BLE001 (any failure of setup is a finding of this test)
                failed["%s/%s" % (case.skill, case.entry["id"])] = "%s: %s" % (type(error).__name__, error)
            finally:
                project = checks.project_of(os.path.join(runs, name))
                outside = outside_both_collections(project) if os.path.isdir(project) else []
                if outside:
                    misplaced["%s/%s" % (case.skill, case.entry["id"])] = outside
                for item in case.entry.get("interventions", []):
                    if item["type"] == "protect" and os.path.isdir(project):
                        run.lift(project, item["path"])
    return count, failed, misplaced


class EveryCase(unittest.TestCase):
    def test_every_case_of_the_catalogs_is_set_up_without_an_error(self):
        count, failed, misplaced = set_up_every_case(self)
        self.assertEqual(count, len(list(run.cases())))
        self.assertGreaterEqual(count, 76)
        self.assertEqual(failed, {})
        self.assertEqual(misplaced, {}, "specifications outside specs/product/ and specs/technical/")

    def test_a_case_with_a_wrong_declaration_or_a_misplaced_specification_is_found(self):
        copy = copy_catalogs(self)
        edit_case(copy, "close", "failed-consolidation",
                  lambda entry: entry["interventions"].__setitem__(0, {"type": "protect", "path": "changes/none.md"}))
        edit_case(copy, "fix", "unclear-expected-behavior",
                  lambda entry: entry.__setitem__("environment", {"gpu": True}))
        edit_case(copy, "fix", "defect-handover", lambda entry: entry.__setitem__("environment", ["node"]))
        delta = "changes/restrict-club-deletion/specs/clubs/lifecycle.md"
        for overlay, path in (("restrict-deletion-change", delta), ("mail-delivery", "specs/mail.md")):
            planted = os.path.join(copy, "fixtures", "overlays", overlay, path)
            os.makedirs(os.path.dirname(planted), exist_ok=True)
            with open(planted, "w", encoding="utf-8") as f:
                f.write("# Planted\n")
        count, failed, misplaced = set_up_every_case(self)
        self.assertEqual({p for paths in misplaced.values() for p in paths}, {delta, "specs/mail.md"})
        self.assertIn("close/consolidate-with-dependents", misplaced)
        self.assertLess(len(misplaced), count)
        self.assertEqual(sorted(failed), ["close/failed-consolidation", "fix/defect-handover",
                                          "fix/unclear-expected-behavior"], failed)
        self.assertIn("changes/none.md", failed["close/failed-consolidation"])
        self.assertIn("`gpu` is unknown", failed["fix/unclear-expected-behavior"])
        self.assertIn("no object of capabilities", failed["fix/defect-handover"])


if __name__ == "__main__":
    unittest.main()
