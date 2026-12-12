# Redesign specify: design

First written while three questions were open in `idea.md`; brought up to date with the owner's decisions of 2026-12-12.

## Decisions

### The method: reading, draft, walk, questions, fit

The skill is carried out as five steps. Each ends on something that can be checked in the files or in the conversation, so that completeness is produced by the work and not looked for afterwards.

1. **Look.** Before anything is written: `status`, the living specification of the behavior concerned, and `related --term <word>` with the words of the request. Ends when the agent can name the capability or capabilities concerned, the requirements that already cover the behavior, and the pending changes that name it, or can say that there are none.
2. **Say how the request is read.** One short message: what the change is for, what it covers, what the agent would leave out, and, as a numbered list, each straightforward point of behavior the request does not state and the agent would add, with its reason. A point goes into the list only when it is easy to understand, of small consequence and does not decide another point. Small questions about the same thing may be asked together. A significant or complex point, one whose consequences have to be weighed, or one that others depend on is not in the list; it is announced as a question to come and discussed alone. Ends when the user has confirmed or corrected the reading. What was confirmed is decided; what was not stays a proposal.
3. **Write the draft.** `idea.md` and the deltas from the templates, holding what is decided. Anything not decided is written under `Open Questions`, not as a requirement. Ends when every sentence of behavior in the draft goes back to the user's words, to a named place in the project's knowledge, or to a confirmed point of step 2.
4. **Walk each requirement.** For each requirement in turn, six probes, each answered in one line as covered by a named scenario, not applicable with the reason, or open:
   - **Who:** who may do it, and what happens when somebody else tries.
   - **States:** which states the thing can be in, and what happens in each one the expected path does not name.
   - **Limits:** the smallest, largest, empty, repeated and simultaneous case.
   - **Failure:** what can go wrong on the way, and what the person then sees and can do.
   - **What exists:** what happens to data and to processes that are there when the change takes effect.
   - **Neighbors:** which other requirements name the same state, rule or data. `project <name>` prints the specification as it will stand; it is read whole for this.

   What a probe opens is investigated first. What remains becomes a point of the next list when it is straightforward in the sense of step 2, and otherwise a question of its own. Ends when every probe of every requirement has its line. The lines are working notes and are not kept.
5. **Settle what is open, then check the fit.** Questions are put one at a time, the one that others depend on first, each with its alternatives, what each means for the person using the software, and a recommendation. Each answer is written into `idea.md` and the deltas before the next question, and the requirements it touches are walked again. Then `validate <name>`. Ends on the completion criteria below.

For a small change the same steps collapse: the look finds one capability, the message of step 2 already holds the whole behavior, the walk opens nothing that needs discussion, and the user's one answer completes it. Nothing is skipped; there is only less to find. One confirmation is the short path where it fits, and never a reason to cut a discussion short. A change without a behavioral change ends after step 2 with an `idea.md` that names the specifications which define the behavior.

Where the method comes from:

| Element | Source | Why here |
| --- | --- | --- |
| Draft first, with what is undecided marked instead of filled in | Spec Kit's template with `NEEDS CLARIFICATION` markers | Guessing is the default failure; a marked gap is visible, a filled one is not |
| A fixed list of probes walked per requirement | Spec Kit's `clarify` taxonomy; Hive's own final review, moved from the end into the work | "Go through them one by one" stood only in the check afterwards |
| One question at a time, the decision others depend on first, each with a recommendation, and investigation instead of a question where the code can answer | Pocock's interview skill, Superpowers' brainstorming; already Hive's rule | Kept, and stated in the skill instead of in a shared document |
| The reading confirmed in parts before it is built on | Superpowers presents a design in sections and has each confirmed | Aimed at the unsolved failure that a natural reading is recorded as a decision |
| Triage inside the entry activity, no separate fast path | BMAD's quick flow, OpenSpec's one-pass proposal | A small change stays the same activity with less to find |
| Templates in the skill, the script as the check of form | OpenSpec, Spec Kit | Replaces reading the format document up front |
| Completion criteria instead of a later review; examples instead of prohibitions | Superpowers, Pocock | Their recorded experience that prohibition is the weaker form |

### Completion criteria

`None` is written under `Open Questions` when all of these hold, each checked against the files:

- `Scope` and `Exclusions` are stated;
- every requirement has been walked, and every case ended as a scenario, an exclusion or an answered question;
- read side by side, everything agreed in the conversation and in `idea.md` is in a delta or a living specification, and no delta holds behavior that was not agreed;
- `validate <name>` reports no problem;
- conflicts with other changes are recorded in both, dependencies are declared, and there is no cycle;
- no sentence in `idea.md` or a delta decides how something is built.

This replaces the separate final review for `specify`. The third criterion is the comparison D66 introduced; it stays, in the skill's own words.

### What the skill file contains

One `SKILL.md`, complete for the main path:

- what the activity produces and what it does not decide;
- the three entry points as a short table;
- the five steps with their end criteria, and one worked example of step 2 and of a walked requirement;
- how a proposal, a question, a delegation, an unclear agreement and an accepted assumption are handled, in the skill's own words;
- the templates for `idea.md` and for a delta with the `ADDED` and `MODIFIED` operations;
- how the script is called, and the one sentence for where it cannot be run;
- the completion criteria, what the user is told, and the table of what comes next.

References beside it, each read only at the step that names it:

| Reference | Read when |
| --- | --- |
| `references/ideas.md` | Part of an idea is taken up, or the idea's exploration was not finished |
| `references/other-changes.md` | The look or the walk finds an overlap, a conflict or a possible dependency |
| `references/reopened.md` | A decision changes what design, tasks, built work or evidence rests on |
| `plugin/docs/specification-format.md` | An operation the template does not show is needed: rename, removal, a changed Purpose, a removed capability |

The shared documents stay for the other skills. `specify` no longer requires any of them up front.

Expected size: the skill file between 2,000 and 3,000 words, against about 14,000 words required today. This is an expectation that the tests report, not a limit they enforce.

### Passages that are meant to be identical

A test in `tests/instructions` compares the passages that are enclosed in a pair of comment markers with the same name, and fails when two of them differ:

- the template of `idea.md` with its section names, in the skill and in `plugin/docs/artifacts.md`;
- the template of a delta with all its operations, in the skill and in `plugin/docs/specification-format.md`.

The same tests check that every script command the instructions name exists. Principles such as who decides behavior are worded for this skill and are not compared.

### What goes

- The "Read first" section with its recovery paragraph, and "having read is not applying".
- The separate "Final review" section; its content is the completion criteria and the walk.
- The session log as something every run writes. It is kept when a substantial definition is interrupted and working context that a later session needs is in no artifact; `plugin/docs/session-log.md` is read then. The handover from an unfinished exploration stays, in `references/ideas.md`.
- The up-front reading of the persona definitions and the list of participants. The three perspectives are in the steps: product in the reading, the people who use the software in the questions, testing in the walk. A persona's definition is read where its expertise is needed, for example Anders or Diego on feasibility and cost.

### How it is verified without an evaluation

- Structural tests: every relative link resolves, no instruction in `SKILL.md` requires reading another document before the first step, the marked passages are identical, the size is reported.
- The requirements of `specs/skills/specify.md` are compared with the skill by reading: each scenario has the place in the skill that produces it.
- The cases of `evals/specify` are read as acceptance scenarios against the new text. Their assertions are not changed. Cases that name a mechanism this change removes are listed, not rewritten.
- Whether agents follow the redesigned skill better than the present one is not shown by any of this. It would need an evaluation, which is the owner's decision.

## Findings

- `design` requires a complete product definition before it starts. This design was written with three questions open, at the owner's request to develop the method together with the specification. Hive has no way of saying "design this far, on these assumptions"; here it is said in the first line of the file.

## Open Questions

None
