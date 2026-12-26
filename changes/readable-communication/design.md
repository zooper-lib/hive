# Readable communication: design

Started on 2026-12-25. The behavior is in the three deltas of this change. This file holds how it is built and how it is shown to work. The owner confirmed the design with all four decisions on 2026-12-25.

## What is given

Read on 2026-12-25. None of this is decided again here.

- **A skill carries what its usual path needs.** `Carried out from the skill` in `specs/skills/activities.md` lets an activity read only the skill, the persona definitions it names for the start and the project's files on its usual path. So what an agent needs in order to tell the user something well stands in each `SKILL.md`, and no shared document is read at the start for it.
- **What a skill costs is measured.** `Footprint` in the same specification records the bytes read before the first action as a budget per skill, in `NEW_SHAPE` of `tests/instructions/test_plugin.py`. On 2026-12-25 twelve of thirteen skills stand between 1 and 62 bytes below their budget. A budget is raised only on purpose.
- **An instruction changes only where a shortcoming is demonstrated.** `Scope` in `idea.md` says so, and it follows the test-driven approach of `docs/testing.md`: the baseline comes before the change, under matched conditions.
- **Seven passages contradict the agreed behavior by their wording** and are reworded in any case, after the baseline, so that the effect can be seen. `Orientation when work is continued` says the amount follows no limit of sentences. A limit stands in `specify` ("Where it starts"), `design` ("Where it starts"), `explore` ("Where it starts"), `implement` (step 1) and `plugin/docs/session-log.md` as "in a sentence or two", and in `plan` ("Where it starts") and `bootstrap` ("Where it starts") as "in a sentence". `idea.md` named five of them; the search of 2026-12-25 over `plugin/skills/` and `plugin/docs/` found these seven.
- **The evaluation tooling is used as it is.** `evals/run.py` leaves a recording valid when assertions or an expected output change, `evals/prepare.py run … --change readable-communication` hands a grader the requirements as this change leaves them, and `tests/tooling/calibration.py` builds invented examples for blind grading. As far as these three were read, no change to them is needed.
- **The rules for evaluations in `AGENTS.md`:** the owner's approval with the cases and the expected number of runs, the owner's subscription only, a control of the automatic memory, records outside the repository.
- **The documentation task** of `idea.md`, "Documentation is part of this change", is taken into the plan as it stands.

## Decisions

### How the evaluation is built

Decided by the owner on 2026-12-25. It settles the approach only. The exact cases, the number of runs and sessions and the tasks belong in the plan, and no run, calibration session or implementation is authorized by it.

**The order.** Criteria first, then the graders, then the skills:

1. The expectations of "What each case is to show" in `idea.md` become assertions of the cases, and the assertions listed there as not fitting are corrected. Both are criteria, so a recording stays valid. No prompt, brief or project file of a reused case changes.
2. The graders are tried on invented answers for the four boundaries of `idea.md`, each planted fault beside a valid sibling, before any real reply is graded. A grader who misses a fault or rejects a valid answer is a reason to examine the requirement, the example, the assertion and the guide before a verdict of the baseline is relied on.
3. The baseline: the seven cases of `idea.md`, and one more in which the next activity starts in the same conversation. Existing recordings are reused where their validity, relevance and compatibility are established again at that time.
4. Grading: one fresh grader per run, given the requirements as this change leaves them. A second grader judges where the first fails an assertion at one of the four boundaries or cannot decide it, and a difference between them is investigated.
5. Each shortcoming is traced to its cause before anything is changed. After a correction the same case is run again under matched conditions.

**Why the graders come first.** A verdict at these boundaries ends as an instruction every user pays for, or as a weakness left in place. Graders have overlooked communication quality before: `evals/results.md` records that they noted none of the weaknesses the owner saw in five answers, and that they split on the answer whose decisive part stood in a reference list. Both were before a requirement existed.

**Why the eighth case.** Tilda (Tester): once "a sentence or two" is gone, a skill that starts in the same conversation may explain again what the user was just told, which `Just told in the same conversation` rules out. None of the seven cases would show it.

**What a result triggers.**

- A requirement that is violated in the baseline: the cause is sought, and the smallest correction that addresses it is made.
- A requirement that is met: nothing is added, and the case stays as regression coverage. One success does not show reliability, and the report says so.
- A scenario that was not reached, evidence that does not suffice, a judgment that stays unresolved: reported as that, and nothing is added.
- The seven passages named under "What is given" are reworded in any case, after the baseline.
- Excess that weakens a reply, the part of Proportion no requirement covers, is looked for in the baseline and brought to the owner where it shows, as `idea.md` says.

**Regression.** Every skill whose text changes gets regression coverage, also a skill outside the eight cases: by the seven passages those are `explore`, `plan` and `bootstrap`. An existing case of that skill is run before and after, where possible one that passes through the changed passage. This protects what the skill did before. It is no coverage of every communication requirement in every skill, and none is aimed at. `plugin/docs/session-log.md` is read only where a session log exists; whether a case reaches it is established in the plan.

**What is demonstrated and what is not.** The report keeps four states apart, per skill and requirement: demonstrated, where the behavior was observed and judged; protected by regression only, where an existing case ran before and after and the communication requirements were not judged; changed and not exercised, where the text changed and no run passed through it; and not observed. The evaluation stays with the agreed requirements and the four boundaries and does not become a campaign across the thirteen skills.

**Code where it can decide.** Where code can decide one of the new assertions, it gets a check in `evals/checks.py` that is tested against a planted violation, as `AGENTS.md` asks. Which assertions those are is established when they are written, and none is assumed here.

**Matched conditions.** A new run is compared with a reused recording only under the same model, effort and settings, as `docs/testing.md` asks. `idea.md` records them for the six recordings.

**What is measured along with it.** The context at the first message to the user and the output up to it, on the same cases before and after, as `Consumption in a run` asks. An increase is stated with its reason. Length is no criterion.

### Where a correction stands, its form and its cost

Decided by the owner on 2026-12-25. It decides no wording and changes no skill.

**A correction stands where the behavior is produced.** It improves the instruction and the example in the step of the skill in which the reply is written, in that skill's words. It says what the user must be able to do with the reply and prescribes no format. No shared passage is added to every skill, and no shared document is read at the start, which `Carried out from the skill` rules out anyway.

Why there: Diego (Developer) pointed to `evals/results.md`, "Why two shortcomings of `specify` come about". 4 of 22 messages of `specify` named a requirement while the instruction to do so stood in the same step and the examples beside it showed the opposite. After the examples were corrected and the instruction moved to the top, five of six messages named the requirements under discussion (`idea.md`, "Requirements are discussed without their names"). Both changed at once, so the record does not separate them. It shows that a rule beside a contrary example was not followed.

**Carrying a correction over.** A correction goes to another skill only when the same underlying cause is established there. Similar wording alone does not justify it. The evaluation report keeps a demonstrated improvement and a transferred correction apart.

**A shared instruction is not excluded for good.** If the evidence establishes a problem that is genuinely shared and would be better addressed by a shared instruction, that evidence goes to the owner before the approach changes.

**Cost.**

- A budget in `tests/instructions/test_plugin.py` is raised on purpose where a demonstrated improvement needs it. The actual change in size and its justification are reported to the owner per skill before the budget is raised.
- About 1,000 additional bytes in one skill is a point at which the correction is reconsidered and discussed with the owner. It is no hard limit, and exceeding it does not show that a correction is wrong.
- Existing safeguards are preserved. Nothing unrelated is cut merely to make room, and each change stays focused, so that its effect can be attributed.

**Over-application.** Tilda (Tester): a reshaped example becomes the template, so a run after a correction includes a situation in which the structure of the example is not needed. What that run is judged by are the agreed requirements on what the reader can do. The specification permits a simpler presentation for straightforward alternatives and does not prohibit sections there, so a presentation does not fail merely because a simpler one would also have been possible, and no grading criterion introduces a restriction of format. What would fail is what a requirement rules out, such as an alternative, a risk or a condition made up for the sake of the presentation, which `Recommendation without competing alternatives` forbids.

**Corrected on 2026-12-25:** when this decision was put, the lead said that `Alternatives that are not substantial` and `Recommendation without competing alternatives` rule out sections where a sentence would do. That was wrong. The first permits a table alone, and the second forbids made-up content. Neither forbids sections.

**What it gives up.** The same requirement is met by different sentences in different skills, and only evaluation shows whether they agree. A coding agent that keeps only the beginning of a skill after a compaction can lose a rule that stands in a later step; that is possible and was not observed.

### The form of a reference

Decided by the owner on 2026-12-25. Nothing is tried in a client and nothing is implemented by it.

**Hive says what the user must be able to reach, and the coding agent's own form is used.** Where a skill has the agent name a file or a passage as a source, it asks for a reference the user can open, to the passage where there is one, written in the form the coding agent and its environment use for file references. Hive prescribes no syntax. It introduces no detection of the client, no table of clients and forms, and no Markdown syntax of its own for every client, so that it stays independent of single coding agents.

- **Where the client supports it,** the meaningful words of the sentence are themselves the clickable reference. That is the owner's preferred form, and `Element mentioned for context` allows it.
- **Otherwise** a clearly identifiable file reference stands beside the statement it supports.
- **Where the coding agent gives no guidance,** a path relative to the project with a line number that was verified, or another unambiguous location where a line does not apply.

**Why no single form.** What the coding agents installed on the owner's machine tell their own agents was read on 2026-12-25. This is guidance to the agent; nothing was looked at in a client.

| Client | What its agent is told to write | Read from |
| --- | --- | --- |
| Claude Code 2.1.358, terminal | `file_path:line_number`, "it's clickable" | The instructions of the session that wrote this |
| Claude Code 2.1.358, extension for VS Code | Markdown links relative to the workspace root, such as `[filename.ts:42](src/filename.ts#L42)`, and no backticks for file references | The text in its `extension.js` |
| Codex 0.177.4, one of two texts | A path in inline code with `:line` or `#Lline`, "Use inline code to make file paths clickable" | The texts in its binary |
| Codex 0.177.4, the other text | A Markdown link with an absolute target, such as `[app.py](/abs/path/app.py:12)`, a plain label and no backticks | The texts in its binary |

Four forms, of which two forbid what another requires. Which of the two Codex texts applies in which situation was not established. No documented signal was found that tells an agent which client shows its reply (`idea.md`, "What the clients make clickable"). The knowledge of what a client can open sits with the coding agent, per client and per version.

**When a skill changes for it.** As decided above, an instruction is added only where the baseline shows references that cannot be followed.

**How it is shown.** Three things are kept apart:

- **Whether the reference identifies the correct source.** A grader judges it on the recorded reply: the reference stands with its claim and names the file and the passage unambiguously, in whatever form.
- **Whether the reference is clickable.**
- **Whether it opens the intended file and, where the client supports it, the relevant passage.**

No recording shows the second and the third. Tilda (Tester) asked for a practical check by a person in the clients at hand, during `implement`. It is one focused look, without testing infrastructure. The report names the clients and versions that were actually checked, and every other client stays not looked at.

**What it gives up.** In a client whose agent writes a path, the user reads the sentence and then a path, not words that are a link. Hive asks for clickability and cannot guarantee it. If the look in the clients showed that one form opens everywhere the owner cares about, that goes to the owner before anything changes.

### The independent reader is not part of this change

Decided by the owner on 2026-12-25. The independent reader stays recorded as a possible experiment, in `idea.md` under "Try an independent reader", and is no planned part of this change. The existing grading and the targeted check of the graders are sufficient for the evaluation as decided above.

- **When it comes back.** If the check of the graders demonstrates a relevant weakness in detecting the structural problems, a pieced-together alternative or a recommendation that is no coherent unit, and the investigation cannot resolve it through the existing requirements, examples, assertions or grading method, the evidence goes to the owner with a proposal for a targeted experiment.
- **What that experiment would use.** Tilda (Tester): on real replies nobody knows what there is to detect, so a trial there cannot fail. The planted pairs of the grader check are where the right answer is known: a reader that answers the same on a faulty answer and on its valid sibling adds nothing at that boundary.
- **What neither shows.** That an agent can reconstruct information from a reply does not establish that a person finds the reply easy to read and to use. Actual use of Hive will give evidence on that.

### What later work has to know

`design.md` is deleted when the change is closed. Three of these decisions hold beyond it, and none is written into the project's knowledge now. Where each would belong is named for `close`, and the owner decides then.

- **A correction to a skill stands where the behavior is produced, with its example, and a shared instruction needs evidence of a shared problem.** It would belong with the rules for `plugin/` in `AGENTS.md`.
- **Hive leaves the syntax of a file reference to the coding agent** and holds no detection of clients, no table of them and no syntax of its own. It would belong in the same place, beside the principle that Hive is independent of project and agent.
- **No grading criterion restricts a format the specification permits.** It would belong in `docs/testing.md`, where case design is described.

## Findings

- A question tool of the coding agent can hide the reply while its dialog is open. `Substantial alternatives` asks for sections the user can read. Whether a skill that puts such a decision through a question tool still meets it was not observed: the evaluation runs have no such tool. Noted on 2026-12-25, nothing is built for it.
- `docs/writing-skills.md` is an untracked draft "for discussion" of 2026-12-24. It was read and is not relied on as a convention.

## Open Questions

None
