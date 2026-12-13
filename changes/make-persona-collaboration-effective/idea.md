# Make persona collaboration effective

## What and why

After `restore-persona-collaboration` (D70), `specify` named a lead and her colleagues, and practical use on Movie Night still showed neither a recognizable lead nor a contribution. The investigation in `docs/findings/persona-behavior-investigation.md` reproduced this under controlled conditions: the skill was delivered whole and the definitions were read, and what came out was a remark by a named persona attached to a question that had been formed without it. On Movie Night the remarks confirmed the recommendation or announced something for later, and alternatives an earlier discussion had recorded were dropped without a word.

This change makes the collaboration part of how a reading and a question are prepared, so that the user receives the result of several professional views and not a comment beside one view (D71).

## Scope

- Priya, Cora and Tilda work on the request before the reading is written, and on every question before it is put. The three sides are stated once, in "Who is working", and steps 2 and 5 apply them.
- The user gets the question and the alternatives as they stand after that work. A change is told as the contribution of whoever made it, with the reason.
- A question found in the files with alternatives and a recommendation is worked on in the same way. The recorded recommendation is not passed on unexamined, and no recorded alternative is dropped without a reason.
- An objection to something the user stated is said with its reason, as the view of whoever holds it, and not pressed. What the user stated stays their decision.
- Priya's messages carry her own judgment and say what a recommendation gives up. Where another view stands beside hers, her judgment carries her name.
- A view that only confirms, repeats or illustrates is not told. Nobody is announced for later. A question nothing changed is put without a contribution.
- The definitions of Cora and Tilda are read at the start, with Priya's. This revises D70 for these two and is explicitly approved by the owner (2026-12-13). Anders and Diego are read when needed, as before.
- The example of a question in step 5 shows one that was changed and one that nothing changed.
- The case `persona-collaboration-resumed` in `evals/specify`: the same matter as `persona-collaboration`, entered at an open question that an earlier session left with a recommendation. Its assertions are labeled by concern: delivery, activation, leadership, collaboration, proportion.
- Established constraints, not decided again:
  - no further document is read, and no check or review step is added;
  - no formal introduction, no round, no acted conversation (D70);
  - a persona is described once, in its definition (D70).

## Exclusions

- The other skills. D71 holds for each when it is rebuilt.
- The persona definitions and `plugin/docs/personas.md`. Neither is changed.
- The size of `specify` in relation to the compaction limit. Measured here, decided elsewhere (`ideas/instruction-architecture/idea.md`).
- Behavior after a compaction, other models, Codex, and the interactive interface. Not exercised.

## Findings

- A list of participants with a rule that they may speak produces labels, not collaboration. The substance the labeled remarks carried was produced by the skill before D70 as well, without any persona.
- Agents reproduce the shape of the skill's example closely. The example of a question is part of the method.
- Reading a definition "when the persona first has something to contribute" left contributions attributed to personas whose definitions were not read.
- The Movie Night project holds a memory note of the coding agent that says "No name labels or intros unless useful". It was read in the session the owner reported. The replays ran without it, and the failure occurred without it.
- From the session records, Hive's instructions come to about 3 characters per token. `specify` is therefore about 7,500 tokens, above the 5,000 that Claude Code attaches again after a compaction. The persona definitions are file reads and are not attached again.

## Verification

- Structure, 2026-12-13: `python3 -m unittest tests/instructions/test_plugin.py tests/tooling/test_hive.py` passes, 62 tests; `hive.py validate make-persona-collaboration-effective` reports that the delta fits.
- Behavior, 2026-12-13: on the Movie Night replay no recorded alternative was dropped silently (before: 2 of 3 runs), no persona was named without a point, and the lead's judgment was graded 2.0 of 2 blind (before: 1.0); on a fresh request the user's stated position was questioned with a reason in 3 of 3 runs (before: 0 of 2) and left with the user; all three definitions were read at the start in 9 of 9 runs. Not improved: the lead's judgment on a fresh request, and the resumed sample case, where the previous text was already acceptable. Headless runs of Claude Code 2.1.346 with `claude-opus-5-5`, effort high, Hive as the only plugin, all on the owner's subscription (no API key, no overage). Counts, cases and what was graded are in `docs/findings/persona-behavior-investigation.md` and `evals/results.md` (batch 11).
- Cost: about 260 tokens more instructions; output including reasoning rose by 10 to 26 percent to the first message.
- Evidence: `hive-reliability-evidence/7-persona-behavior/`, outside the repository.
- Not verified: later turns beyond the third, sessions after a compaction, other models, Codex, the interactive interface, and the owner's own practical use.

## Open Questions

None
