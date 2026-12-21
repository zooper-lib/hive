"""Every case of the catalogs can be set up: the verification of D109 that stays in the repository.

Each case is set up with `run.py setup` as the maintainer does, with the real protection of files where the system
offers it (macOS) and its test double elsewhere. The capabilities of the machine come from the double, because they
belong to the machine, not to the case. No model is called.
"""

import io
import os
import shutil
import stat
import tempfile
import unittest
from unittest.mock import patch

from evals import run  # noqa: I001 (puts evals/ on the path that checks needs)
from evals import checks
from synthetic import MACHINE, copy_catalogs, edit_case, protection

REAL_PROTECTION = hasattr(os, "chflags") and hasattr(stat, "UF_IMMUTABLE")


def set_up_every_case(test):
    """Set up each case in a fresh folder of runs; what was refused or failed, by case. Every protection set at
    setup is lifted again, so the folder can be removed."""
    runs = tempfile.mkdtemp()
    test.addCleanup(shutil.rmtree, runs, True)
    failed, count = {}, 0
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
                for item in case.entry.get("interventions", []):
                    if item["type"] == "protect" and os.path.isdir(project):
                        run.lift(project, item["path"])
    return count, failed


class EveryCase(unittest.TestCase):
    def test_every_case_of_the_catalogs_is_set_up_without_an_error(self):
        count, failed = set_up_every_case(self)
        self.assertEqual(count, len(list(run.cases())))
        self.assertGreaterEqual(count, 76)
        self.assertEqual(failed, {})

    def test_a_case_with_a_wrong_declaration_is_found(self):
        copy = copy_catalogs(self)
        edit_case(copy, "close", "failed-consolidation",
                  lambda entry: entry["interventions"].__setitem__(0, {"type": "protect", "path": "changes/none.md"}))
        edit_case(copy, "fix", "unclear-expected-behavior",
                  lambda entry: entry.__setitem__("environment", {"gpu": True}))
        edit_case(copy, "fix", "defect-handover", lambda entry: entry.__setitem__("environment", ["node"]))
        count, failed = set_up_every_case(self)
        self.assertEqual(sorted(failed), ["close/failed-consolidation", "fix/defect-handover",
                                          "fix/unclear-expected-behavior"], failed)
        self.assertIn("changes/none.md", failed["close/failed-consolidation"])
        self.assertIn("`gpu` is unknown", failed["fix/unclear-expected-behavior"])
        self.assertIn("no object of capabilities", failed["fix/defect-handover"])


if __name__ == "__main__":
    unittest.main()
