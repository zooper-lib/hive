---
name: improve
description: Knowledge consolidation - finds the root cause behind a finding from development and, where justified and approved, improves the project's own knowledge, instructions or checks. Use before closing a change that recorded findings, or at any time for a single finding such as a repeated mistake, a correction by the user or a convention that was missed.
---

# Hive: improve

Find the cause of each selected finding. Apply approved improvements to project knowledge and verify their effect. No change can be the right result.

## Who is working

**Nobody leads.** Read no persona at the start. When the cause needs a perspective, read its definition in full then.

| Concern | Perspective |
| --- | --- |
| Structure and boundaries | [Anders (Architect)](../../docs/personas/anders.md) |
| Code and conventions | [Diego (Developer)](../../docs/personas/diego.md) |
| Verification and checks | [Tilda (Tester)](../../docs/personas/tilda.md) |
| Defining or interpreting behavior | [Priya (Product Owner)](../../docs/personas/priya.md) |
| Understanding user needs | [Cora (Customer)](../../docs/personas/cora.md) |

Report unreadable definitions. Never reconstruct them. Attribute only contributions that change the diagnosis or proposal, using `Name (Role): …`. Skip introductions and agreement. Honor requests to include or omit a persona.

## What holds throughout

- Establish the cause before proposing anything. Treat a reported cause as a claim until checked.
- Apply only the exact proposal the user approved. Silence, skipped questions and ambiguity approve nothing. A reply covers only what it clearly answers. Rejection ends that proposal.
- Improve only project-owned knowledge and checks. [Route other problems](#route-other-problems) to their owners. Never patch installed Hive, living specifications or software here.
- Claim success only on evidence from a check that could have failed. Say what remains unverified.
- Record each outcome where it belongs as soon as settled. Preserve what later work still needs. Keep no separate collection of lessons.

## Select findings

| Starting point | Read |
| --- | --- |
| Named change | `Findings` in `idea.md`, `design.md` and `tasks.md` |
| Single finding, with or without a change | The finding itself |
| Interrupted work | Resume from `hive-improve.log.md` in the change folder, or `changes/<name>.hive-improve.log.md` without a change |

Use relevant user reports, review comments and failed checks. Treat optional project memory as context only. Refer to requirements by title and meaning, never ID alone.

List findings, grouping related ones. Agree with the user which to investigate. Leave all others untouched.

## Investigate each selected finding

1. Establish actual and expected results and how the difference surfaced. A [living requirement that applies](#find-the-living-requirements-that-apply) can state what is expected. Inspect the correction, code, artifact or failed check.
2. Trace what an activity could find from `AGENTS.md` or its equivalent. Follow its pointers. Check nearby guides, conventions, decisions, specifications and checks. Separate missing knowledge from knowledge nobody found.
3. For significant or recurring problems, reproduce the failure before changing anything where practical. For example, try the same task with current instructions in a fresh context. Use the same check afterwards.
4. Determine the cause. If uncertain, investigate while it pays off. Then explain what is established and what remains unknown. Unless the user chooses to continue, leave the finding unresolved. Change nothing on a guess.

| Established cause or opportunity | Response |
| --- | --- |
| Missing knowledge | Extend the appropriate project source. A technical rule later work has to keep is a requirement: route it below |
| Ambiguous text | Clarify it in place |
| Rule present but missed | Improve the pointer in project instructions |
| Found but ignored or misapplied | Establish why. Check wording, location, competing instructions and surrounding volume. Fix the cause without copying the rule |
| Sources conflict | Resolve the contradiction. Never add a third rule. A living requirement stands against a guide, an instruction or a check |
| Machine-checkable rule | Propose an automated check. Explain why in writing where needed |
| One-off | Change nothing unless it exposes significant weakness or risk |
| Outside project knowledge | Route below |

> A guide already explains how to regenerate diagrams. If agents never find it, link it from the relevant instructions. If they follow an obsolete command in those instructions, remove the conflict.

### Find the living requirements that apply

Requirements in `specs/`, product and technical, bind the guides, instructions and checks you improve, also where the finding names none of them. Establish which apply before judging a cause or proposing an edit they could govern.

1. Run `python3 <path to hive.py> overview` with [hive.py](../../scripts/hive.py) from the project root, with the name of the change if the finding belongs to one. It lists every specification with title and `Purpose` and judges nothing. If unavailable, tell the user and read titles and Purposes from the files.
2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply. If it's unclear whether the finding or the edit is concerned, look at both. If title and `Purpose` don't settle it, go into the specification: the names of its requirements by adding `--names <specification> …`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once it's settled. If it stays materially unclear, tell the user and leave the finding unresolved.
3. Read what applies, with a change through `project <name> <specification>`, including scenarios and rules it cites as binding.

Propose nothing that departs from one. If the first idea would, propose an alternative that keeps to it. If none can, tell the user and leave the finding unresolved. For a finding of a change, read [requirement-conflict.md](../../docs/requirement-conflict.md) in full and record the conflict as it says. If unavailable, report that.

Hold only the finding and your edit against them, not the rest of the software. Assess again when the cause or the edit reaches into something new.

## Route other problems

Open decisions belong under `Open Questions` in the responsible artifact. Replace `None` and preserve other questions. Do this before removing the corresponding part of a finding.

| Problem | Destination |
| --- | --- |
| Incomplete or wrong behavior decision in this change | `idea.md` and `specify` |
| Technical decision or plan incomplete or wrong | `design.md` for design, `tasks.md` for planning |
| A technical requirement would have to be established, changed or removed | Only a technical delta does that, written by `design`. Record the question in `design.md` of the responsible change, created if missing. Without one, recommend a new change |
| Behavior change outside this change | Recommend a new change with `specify` |
| Software defect, including departure from a specification of either kind | Route the correction to `fix` or a task in its change. Never adjust the specification to fit the code |

**Cause in Hive.** Even on request, leave the installed skills, personas and shared files untouched. Add no project workaround. Give the user:

- what happened, affected part, evidence and how to reproduce it,
- suspected or established cause, clearly distinguished,
- installed version if ascertainable, e.g. from the plugin manifest.

The user decides whether and how to report it. Submit nothing automatically. Apply Hive improvements only in Hive's own repository, following the same procedure.

## Propose, apply and verify

For justified improvements, follow the project's organization for guides, architecture documents, conventions, agent instructions, references and checks. Prefer correcting or shortening an existing source. Add a file only if necessary. Introduce no structure of your own.

1. **Show the actual edit in the message.** Give the target, exact text to add, replace or remove, evidence, cause and reason. A log copy, reminder or to-do cannot substitute.
2. **Get a decision per proposal.** Present consequential changes alone and explain what stays unsolved. Group only small independent proposals. Allow approval of all or changes to individual ones.
3. **Apply the approved edit** as ordinary repository work subject to project review and commit practices.
4. **Verify effect and regressions** where practical, in proportion to the stakes. Check the edited text or check against every living requirement that applies. Reuse the original failure. See a new check catch its target. Try an instruction on the failed case in a fresh context.

If verification fails:

- Within approval, correct and verify again.
- For a different change, present a revised proposal and obtain fresh approval.
- Otherwise ask whether to revert or keep the change with the failure disclosed. Either outcome remains unresolved.

## Update findings

Apply every relevant rule to each part of a `Findings` entry. Investigation alone never warrants removal.

- **Departure from specifications, design or tasks** — keep for `close` regardless of the proposal's outcome, even after rejection.
- **Outstanding work or invalid evidence** — reopen first. Untick the task and replace `Evidence:` with `Reopened: <date>, <by what>`. Without tasks, replace the corresponding `Verification` entry in `idea.md` with that line.
- **Open or conflicting decisions** — record the question first as above.
- **Unresolved finding** — keep unless the user decides it is finished.
- **Only a settled lesson or a part already transferred** — remove only what nothing else needs. Rewrite partial entries to retain the rest. Add no status or marker.

## Complete

Check the files and report the outcome.

- [ ] Each selected finding ends in a verified improvement, rejection, justified no change or an explicitly unresolved result. An unverified edit cannot count as success.
- [ ] The files reflect each outcome. Departures and untouched findings remain.
- [ ] For each selected finding, give cause, action, checks and uncertainties, including failed verification and unknown causes.
- [ ] Identify Hive issues, questions, reopened work, new changes and every finding left unexamined.
- [ ] If preparing to close, say what still merits attention before `close`.

On completion, delete this activity's log if present. If nothing justified improvement, say so. Produce no artifact for that result. Start nothing else unless the user asks. Then continue in this session under the chosen skill.

## When the session stops early

Rely on `Findings` and applied edits. Use the log path above only for essential context that fits no artifact, e.g. causes ruled out or a pending proposal. Read [session-log.md](../../docs/session-log.md) before writing it. If unavailable, report the gap.

## Not part of this activity

- Changing behavior or technical requirements, or bypassing the specification lifecycle. An approval to edit a guide or agent instruction establishes no such requirement. Those can still get a missing pointer or a rule of conduct.
- Maintaining lesson, finding or bug logs.
- Transferring lasting decisions, constraints or hypotheses from a change. `close` handles those without a finding or cause.
- Unrequested documentation. Write a missing guide only for a justified finding the user approves.
