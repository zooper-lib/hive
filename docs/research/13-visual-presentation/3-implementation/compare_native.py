"""Does Hive's drawing show the same words, in the same order, as Claude Code's own?

usage: compare_native.py make <template.jsonl> <cwd> <config-dir>   writes replay sessions, prints their ids
       compare_native.py compare <native.txt> <hive.txt>
The replies are the samples of the presentation tests with contributions and the cases below. The comparison
of 2026-12-15 used 77 recorded replies instead. Numbers of list items count as words;
marks (bullets, bars, table lines, colons, brackets) do not.
"""
import importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, "../../../../tests/presentation/sample-replies.json")
NAMES = r"(?:Priya \(Product Owner\)|Cora \(Customer\)|Anders \(Architect\)|Diego \(Developer\)|Tilda \(Tester\))"
CASES = [
    "Same numbers:\n\n1. One\n1. Tilda (Tester): Two\n1. Three\n\n   More of three.\n1. Four",
    "Growing numbers:\n\n8. Eight\n8. Cora (Customer): Nine\n8. Ten\n\n   More of ten.\n\n   ```js\n   let ten = 10\n   ```\n8. Eleven",
    "Links:\n\nCora (Customer): See [the guide][1].\n\nAlso [the other][2].\n\n[1]: https://example.com/one\n[2]: https://example.com/two",
    "Inside an item:\n\n- Alpha text.\n\n  Diego (Developer): Queue it, with `code`.\n\n  More alpha text.\n  - nested alpha\n- Beta text.",
    "Inside a numbered item:\n\n1. Alpha text.\n\n   Cora (Customer): Keep it.\n\n   More alpha text.\n1. Beta text.",
    "Nested items:\n\n- Outer\n  - First inner\n  - **Tilda (Tester):** Second inner\n  - Third inner\n- Last outer",
    "Lettered list stays whole:\n\n- Outer\n  1. Cora (Customer): lettered one\n  2. lettered two\n\nTilda (Tester): This one is set apart.",
    "Quote:\n\n> Before the quote.\n>\n> Anders (Architect): Split it.\n>\n> After in the quote.\n\nEnd of cases.",
]
if sys.argv[1] == "make":
    spec = importlib.util.spec_from_file_location("make_replay", os.path.join(HERE, "make_replay.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    recorded = [r for r in json.load(open(REPO)) if re.search(NAMES + r"(?::|\*\*:)", r)]
    sets = [CASES] + [recorded[i:i + 14] for i in range(0, len(recorded), 14)]
    for s in sets:
        m.TURNS = [(f"Question {n + 1}.", r) for n, r in enumerate(s)] + [("Last question.", "ENDOFREPLAY")]
        m.main(*sys.argv[2:5])
else:
    def words(path):
        t = open(path, encoding="utf-8").read()
        t = t[t.index("Question 1."):t.index("ENDOFREPLAY")]
        return re.findall(r"[^\W_]+", t)
    a, b = words(sys.argv[2]), words(sys.argv[3])
    at = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), None if len(a) == len(b) else min(len(a), len(b)))
    print(f"{len(a)} words native, {len(b)} with Hive:", "the same words in the same order" if at is None else f"differ at {at}: {a[max(0,at-6):at+6]} / {b[max(0,at-6):at+6]}")
