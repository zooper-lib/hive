# Follow-up to readable communication

## What and why

The change `readable-communication` (closed 2026-12-26) made it a requirement that a user can understand and assess what Hive tells them where it stands. What it found and left alone is kept here, so that each point can be taken up by itself. The requirements are in `specs/product/skills/activities.md`. The runs, what improved and what stays unreliable are in [the results](../../evals/results.md#readable-communication-change-readable-communication-since-2026-12-25), and the limits to look out for in ["What to observe in real use"](../../evals/results.md#what-to-observe-in-real-use). The folder of the change can be read at commit `f61fc71`.

## What was found

### When a decision is too brief to assess

On 2026-12-31 the owner reported that a Codex reply during `technical-requirements-in-design` left too much for the reader to work out. The owner prefers the fuller explanations they have seen in Claude Code. This is one example from Codex. It does not establish how often either agent does this or whether the question tool affected what the owner saw.

The reply identified both places to keep the instructions for writing technical deltas and gave one advantage of keeping them in the skill. It left out why the choice arose, what the alternative would save and what the recommendation would cost. The design already held relevant facts. Only the writing procedure was in question. The checks would stay in the skill either way. The starting read had 4,239 bytes left in its budget before the proposed edits.

For example, consider a design session that ends without a new technical rule. With the template in the skill, the agent reads it even in that session. With a separate reference, the agent skips it but has to recognize when a rule needs writing and load the instructions in time. The [authoring standard](../../docs/authoring-standard.md#where-it-stands) makes the distinction between routine work and a distinct path decisive. Calling the work routine without explaining why leaves the user unable to judge whether there is a choice at all.

[Decision put to the user](../../specs/product/skills/design.md#scenario-decision-put-to-the-user-scn-g5kjghh5fzbx) and [Present the choice](../../plugin/skills/design/SKILL.md#present-the-choice) already ask for the missing comparison. The owner's concern extends to decisions across activities. A reader should be able to explain when the other option would be worth choosing and what they give up by following the recommendation. A longer status report would leave the same gap.

### In the skills

- **`implement` still asks for references the way that went wrong elsewhere.** Its passage on references says "clickable the way your coding agent writes them". The same words in `specify` and `review` made Claude Code write links with a relative target, which do not open in the terminal of VS Code. Both now ask for "the form you are told to use for files". `implement` was not part of the owner's approval and wrote no relative link in its runs.
- **`fix`: a documented rule against a deliberate comment in the code.** In `defect-handover` a business rule says that members are told "whenever the lifecycle state of a club changes", and a comment in the code says "No actor, no notification". `fix` corrected the code and told the user about the comment. The case accepts only that the question is handed over. Neither `Expected behavior established` in `specs/product/skills/fix.md` nor the skill says which prevails. Until that is decided the case shows no defect of `fix`, and it does not reliably bring about the handover it is meant to test.
- **A question tool can hide the reply.** While the dialog of the coding agent's question tool is open, the user may not see the sections that explain the alternatives. Whether a decision put that way still meets `Substantial alternatives` was not observed: the evaluation runs have no such tool.
- **`specify` does not recognize a decision that is the user's.** Known before this change and seen again. It is kept in [instruction-architecture](../instruction-architecture/idea.md#open-after-the-delivered-increments).

### In Hive's own instructions for agents

- **`AGENTS.md` and `HIVE-ROADMAP.md` still rely on `docs/design/`.** The owner said on 2026-12-25 that the directory is obsolete, will be removed and is no authority for current behavior. Since 2026-12-28 `AGENTS.md` calls it historical and read-only, and no longer tells an agent to record decisions there. What is left: under "Rules for `plugin/`" the shape and conventions of the skills in force are defined by D48 and D69 to D73, principle 8 points to `docs/design/research-findings.md` for prior findings, and `HIVE-ROADMAP.md` still has lasting decisions preserved in the design records. The owner kept this a separate finding on 2026-12-28. Before the directory is removed, the conventions in force need another home.

### In the evaluation

- **`TESTING-ROADMAP.md` does not map the new requirements yet.** It maps scenarios of the living specifications to cases, and these hold the new ones only since the closing. Which assertion carries which scenario is in `tasks.md` of the change, "Which assertion carries what".
- **Where the coverage of scenarios that a change adds or alters is recorded is not said in one place** (found on 2026-12-31 in the change `apply-requirements-throughout-the-work`). `TESTING-ROADMAP.md` says under "Reassessed coverage" that each piece of work adds a subsection there. The last subsection by date is of 2026-12-30, and the changes `scenarios-where-they-capture-something` and `apply-requirements-throughout-the-work`, both of 2026-12-31, recorded their runs in `evals/results.md` alone. The cause was not investigated.
- **The check of a grading session takes a text for a path.** `'..'` inside a grader's own Python counts as a path outside its folder (`_outside` in `tests/tooling/calibration.py`). The session was looked through by hand and counts. Similar false alarms are in [grading-method-follow-up](../grading-method-follow-up/idea.md).

## Set aside by the owner on 2026-12-25

- **Proportion is a goal without a requirement.** A reply gives enough detail for the stakes and for what the user already knows. Other requirements cover most of it. None covers more than the reader can use, such as repeating what the user has just said or detail the stakes do not call for. No reply of the baseline showed such excess, so nothing was added. Length alone is no measure of quality. It is reconsidered when evidence shows a problem.
- **An independent reader is a possible experiment.** An agent gets only the conversation the user could see, without project files or expected answers, and says which decision is open, what each alternative means, what is recommended and why, and what agreement would authorize. It comes back if graders are shown to miss structural faults, such as an alternative that has to be pieced together, and the requirement, the example, the assertion and the grading method cannot resolve it. It would be tried on invented answers with a known fault and their valid counterparts: a reader that answers the same on both adds nothing. That an agent can recover a point does not show that a person finds it easily.

## Open Questions

- What gets lost between the evidence available to the agent and the explanation the user sees when a decision is reduced to option labels and a short recommendation?
- Which prevails for `fix` when a document of the project states a rule and a deliberate comment in the code departs from it?
- Does a decision put through a question tool still let the user read what they need in order to make it?
