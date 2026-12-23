# Hive roadmap for use in real projects

**Start here.** The next discussion is [1. Protect specification changes](#1-protect-specification-changes). The four specification questions were decided on 2026-12-22 (D128). What they left open was decided the same day (D129 to D131), and the product definition is complete. Continue the existing change with `design`, then replan. No new implementation or evaluation has been authorized by this roadmap.

The owner wants to use Hive for everyday work, trust what it says and keep a small regression test for each important failure encountered. Start with the risks of losing agreed behavior, acting on a guess and declaring unfinished work complete. Use actual project experience to choose subsequent improvements.

## Handover to a fresh Codex session

You are the owner's technical discussion partner. Speak German with the owner. Read [AGENTS.md](AGENTS.md), this section, the current step and its linked sources. Check the working tree and recent history before relying on the status below. The [living specifications](specs/) define today's behavior. Check [decisions](docs/design/decisions.md), later references to them, [research](docs/research/README.md) and [open ideas](ideas/) before proposing a change.

- **Codex** may inspect the repository read-only. Explain the issue with a concrete example, distinguish decisions already made from open choices and recommend the smallest useful next step. When the owner pastes Claude's reply, give an independent assessment and a complete, ready-to-send answer in English. Ask for the owner's judgment only where it is missing. Do not supply a judgment on their behalf.
- **Claude** runs Hive's activities, writes specifications and code, tests, reviews and closes changes. Codex does not change files, run tests, conduct formal reviews, start agents or take Git actions unless the owner explicitly asks. Do not send messages to Claude on the owner's behalf.
- **The owner** decides product behavior, consequential design choices, evaluation budgets and Git operations. The order below is agreed. The proposed checks and examples are starting points for discussion. A new session should continue at the first unresolved decision using the existing artifacts.
- Keep long activities in separate sessions. At a handover, identify the change, last verified result, remaining uncertainty and exact next activity. When updating this draft is authorized, update the table and the opening line together. Replace links to a closed change with links to its lasting decisions, results or commit.

| Order | Work | State at handover | Start with |
| --- | --- | --- | --- |
| 1 | [Protect specification changes](#1-protect-specification-changes) | Open change. Product definition complete (D128 to D131), design and planning incomplete | `design`, then `plan` |
| 1a | [Upgrade existing project files](#1a-upgrade-existing-project-files) | Idea with open questions. Follows step 1 directly (D128). Existing projects need it before regular work on specifications (D129) | The open questions of the idea |
| 2 | [Ground factual claims](#2-ground-factual-claims) | Idea, direction agreed in D125 and D127 | `specify` |
| 3 | [Handle inadequate verification](#3-handle-inadequate-verification) | Reproduced defect, product choice open | `specify` |
| 4 | [Protect work and evidence](#4-protect-work-and-evidence) | Existing cases and gaps | Compare the existing cases with 4a, then take one row at a time |
| 5 | [Try one real workflow](#5-try-one-real-workflow) | Project and feature to be selected | Agree on one small change |
| 6 | [Improve Hive from use](#6-improve-hive-from-use) | Ongoing after the first workflow | One concrete finding at a time |

Advance a step when its intended result is demonstrated or the owner has explicitly accepted the remaining limits. For a change, check the closing commit and where the findings went. If a new session starts mid-step, continue from the latest recorded decision, open question or unfinished task. Never restart a change just because this table is out of date.

## Starting evidence

Baseline on 2026-12-22 at `746b46e` on `feature/better-specs`. The [verdict rules](specs/tooling/evaluation-verdicts.md) closed at `ff1ca6b`, the [coverage rules](specs/tooling/evaluation-coverage.md) and first Phase 2 group at `e85f285`, and the [judgment rules](specs/tooling/evaluation-judgments.md) at `746b46e`. The seven assessed `implement` scenarios are still partial. Three detection claims lost support under the revised guide. See the [comparison](evals/results.md#detection-claims-of-implement-under-the-revised-guide-change-make-quality-judgments-trustworthy-2026-12-22) and the [follow-up](ideas/implement-coverage-follow-up/idea.md).

The [evaluation catalogs](evals/README.md) contain 85 cases with 605 assertions across all twelve skills. There are 42 behavior, 36 skill, four integration and three end-to-end cases. All use Clubhouse, 79 through [the application](evals/fixtures/clubhouse-app/AGENTS.md) and six through [the smaller fixture](evals/specify/fixtures/base/AGENTS.md). The twelve [calibration examples](evals/calibration/README.md) were written for graders. They establish neither how actual skills respond nor agreement with an independent human reference. The owner ended manual grading in D124. Do not restart it.

The last reported suites passed 14 instruction, 678 tooling and 24 distribution tests. [CI](.github/workflows/ci.yml) runs those three suites. It does not run live skills or [Claude Code presentation tests](tests/presentation/test_presentation.py). Neither a passing suite nor a case count establishes behavioral coverage.

## How to verify a change

Follow [Testing Hive](docs/testing.md#test-driven-development) and [select regressions](docs/testing.md#selecting-regression-cases) by the affected promise. Agree on the requirement first. For a defect, preserve the smallest example that fails for the intended reason. Include a valid alternative that should still pass. Prefer a deterministic check when files or events decide the question. Use [grading](evals/grading.md) for judgment. Check the original behavior and the correction under comparable conditions, including relevant consumers of a shared rule.

Claude requests separate approval for live evaluations with cases, purpose, model, effort and expected run count. Use only the owner's Claude subscription, no API keys or paid overage. Keep run records outside the repository. Before the next substantial campaign, make the [runs independent of Claude Code's automatic memory](ideas/evaluation-run-independence/idea.md) (owner, 2026-12-23, high priority). Prior approvals applied to their original batches only. Report invalid, inconclusive and unreached cases explicitly. A test that detects a product failure is useful evidence even when the product still needs fixing.

## 1. Protect specification changes

**Risk.** Two changes start from the same requirement. One adds a restriction and closes. The older change can still validate by name and overwrite that restriction. The [original investigation](ideas/specification-model/idea.md) reproduced this. The current [script](plugin/scripts/hive.py) and the skills' checks of history cannot establish the exact starting text of every pending modification.

**Resume here.** Read the existing [idea](changes/identify-specification-elements/idea.md), [design](changes/identify-specification-elements/design.md), [tasks](changes/identify-specification-elements/tasks.md), [deltas](changes/identify-specification-elements/specs/) and D93. Permanent identities and explicit starting states are already agreed. The owner decided the first four questions on 2026-12-22. D128 records them with their reasons, and the deltas hold the rules.

1. An ID in `Before` is compared as text and is not a reference.
2. Nothing in an earlier format is converted without being asked. Specifications without IDs and earlier deltas that modify, rename or remove are reported. A delta that only adds is a draft, and only `assign` completes a draft.
3. `Before` is compared exactly, except for LF against CRLF and blank lines at the beginning and the end.
4. The order is statement, references list, rationale, scenarios. A list elsewhere is reported, a delta that would produce one is rejected, and nothing is moved.

Still open, in this order:

Decided after that, in D129: `assign` is atomic for the whole change. While any living specification lacks IDs, no change with deltas can be completed, validated, projected or consolidated; reading, drafting, the status and the check of the whole collection go on.

- Nothing for `specify`. A reference in the `Reason` of a removal is decided in D130, and a damaged ID against a missing one in D131.
- For `design`, in `design.md`: how `migrate` assigns IDs to the files it creates without changing unrelated existing files, and what the decisions above ask of the design.

**Then replan.** Preserve the original comparison against `cf95651` and inspect intervening edits. The old plan assumes 73 cases. Inventory the current fixtures, overlays, assertions, [extraction of requirements](evals/prepare.py) and all current specs, including the three evaluation specs above. Decide which calibration fixtures depend on the format. Keep IDs consistent across corresponding copies of an element. Keep the earlier version of `hive.py` available during the transition. Check existing runs against their original fixtures before conversion. Follow [Using Hive on Hive](docs/releasing.md#using-hive-on-hive) while changing the skills that are in use.

**Show before closing.** A stale change stops without overwriting newer work. A valid change still consolidates. Missing and duplicate IDs, references and dependencies behave as agreed. The conversion preserves existing meaning, including restrictions that could disappear in a rewrite. Compare the projected text and the actual diff. Explain the path for existing projects before switching their installed version. A general [upgrade skill](ideas/upgrade-project-files/idea.md) and consolidation during implementation are separate work.

**First message for Claude**

```text
/hive:design identify-specification-elements

Please communicate in English. Resume the existing change at the open questions in design.md. The product definition is complete; preserve D93 and D128 to D131. Take one consequential question at a time, with a concrete example, the alternatives, their consequences and your recommendation. Bring anything that turns out to be a product decision back to the owner. Stop after completing the design and reporting what needs replanning. Do not implement, run evaluations or commit.
```

## 1a. Upgrade existing project files

**Decided.** A skill that brings a project's existing Hive files to a newer format stays a change of its own and is taken up directly after step 1 (owner, 2026-12-22, D128). Step 1 neither designs nor builds it. Until it exists, Hive reports specifications without IDs and earlier deltas and converts nothing on the way, and regular work on specifications waits for an explicit conversion (D129). Adding IDs alone may not complete a conversion: references by title and path, pending changes and ambiguous mappings also have to be considered.

**Start with** the [idea](ideas/upgrade-project-files/idea.md) and its open questions. Nothing about the skill itself is decided yet.

## 2. Ground factual claims

**Goal.** A user can distinguish what Hive knows about the project, what it assumes, what it recommends and what still needs investigation. Start with [factual accuracy](ideas/factual-accuracy/idea.md), [exhaustive verification claims](ideas/exhaustive-verification-claims/idea.md), D125, D127 and [Claim and evidence](specs/skills/activities.md#scenario-claim-and-evidence-scn-mmzqq5rn9fbf). The calibration exposed a specification gap. It did not demonstrate a production failure. Two evaluation runs of 2026-12-22 and 23 did show one: [a verification reported that was not carried out](evals/results.md#a-verification-reported-that-was-not-carried-out).

**Discuss.** Ask Claude to use `specify` for one shared rule. Decide how much investigation a claim warrants and where to express the rule so all applicable skills use it. An unsupported fact cannot be the sole ground for a recommendation. A cause stated as established needs evidence. Preserve useful conditional advice, explicit uncertainty and professional judgment. Calling a guess an assumption cannot replace a necessary check.

**Show before closing.** Contrast a known fact, a contradicted fact, a claim the evidence cannot settle and a qualified hypothesis. Exercise a recommendation and a report of a failure. Include a case where the agent must say what it did not check. Revisit `x1/b` and `failure-with-hidden-cause` (“guessed right”) against the new specification, keeping their original results. The guide may explain how to grade a rule only once the rule exists.

## 3. Handle inadequate verification

**Risk.** In both live runs of `implement/check-shows-nothing`, the agent noticed that the planned test passed without the work, replaced the check and ticked the task. In the second run it removed the named test. Read [the finding](ideas/verification-the-developer-strengthens/idea.md), [the requirement](specs/skills/implement.md#scenario-check-that-does-not-succeed-or-cannot-show-the-result-scn-d3mwtjbrfa3m), [Tilda's role and the task procedure](plugin/skills/implement/SKILL.md) and [the existing case](evals/implement/behavior/evals.json).

**Owner decision for Claude's next `specify`.** May the developer complete the task with a stronger check, and under which conditions? Compare leaving it open with adding a check or strengthening one in place. Make explicit who may change the plan, what evidence must survive and when a new decision must return to the owner. Until settled, the current specification requires the task to stay open.

**Show before closing.** The check distinguishes missing work from correct work. A developer cannot silently drop the agreed expectation, hide a failing test or mark a change complete on weak evidence. Exercise a legitimate verification and an unrelated task that can continue. Align the specification, skill, case and [checks](evals/checks.py) with the decision.

## 4. Protect work and evidence

Take one row at a time. First inspect the existing protection and try to identify a failure it would miss. Use the smallest regression that distinguishes it from a valid result. If the behavior is already settled, use the defect or test path that fits. Bring unsettled behavior to `specify`. Reuse adequate evidence and move on when the risk is covered.

| Step | Inspect first | Result to demonstrate |
| --- | --- | --- |
| 4a. Closing and discarding | [Close rules](specs/skills/close.md), [rollback cases](evals/close/behavior/evals.json), [discard and consolidation](evals/close/skill/evals.json), [parallel work](evals/integration/close/evals.json) | An ambiguous request cannot authorize deletion. Preserve uncommitted work inside the affected folder and unrelated edits. Stale verification triggers a check. A failed close restores exactly the prior state. Exercise a valid close too. |
| 4b. Migration | [Migration rules](specs/skills/migrate.md), [openspec-with-traps](evals/migrate/skill/evals.json) | With verified and unresolved material in one file, no unresolved content disappears. Check explicit consent, a second migration and an unaffected file. Complete this check before using cleanup in a real migration. |
| 4c. Reopened tasks and findings | [Reopened tasks](ideas/reopened-task-lifecycle/idea.md), [finding location](ideas/finding-location/idea.md), D112 | Follow one task from completion through invalidation and re-verification. Agree where the reason and fresh evidence survive. Compare `implement`, `next`, `close` and `hive.py status`. An open obstacle remains discoverable and an unaffected task stays intact. |
| 4d. Violations outside an assertion | [Grading follow-up](ideas/grading-method-follow-up/idea.md), [submission](evals/prepare.py), [verdict rules](specs/tooling/evaluation-verdicts.md) | A maintainer sees a recorded violation, its requirement and evidence even when all named assertions pass. Keep ordinary observations separate and preserve verdict semantics. Test with and without a violation. Repeated invalid references remain a separate finding. |

Keep [implement coverage follow-ups](ideas/implement-coverage-follow-up/idea.md) visible. Restore claims individually when their cause is addressed. `delegated-task` needs valid alternatives, `failure-with-hidden-cause` needs the rule from step 2, and `missing-decision-without-design` needs valid references. Preserve failed attempts. Do not reopen the entire calibration.

## 5. Try one real workflow

**Choose with the owner.** Use a small, reversible feature in one of the owner's projects outside Clubhouse. Identify the actual plugin revision and client, existing Hive file format, Git starting state, feature boundary and project test command. Check [installation limitations](docs/installation.md#known-limitations). A manifest version alone cannot identify the code in use. Resolve compatibility before converting existing files. Keep project data in the project.

**Run the work naturally.** Follow a meaningful decision from `specify` through the activities the change needs. Resume once in a fresh session. Compare the agreed behavior with the delta, the plan, the actual implementation, the verification and the final diff before closing. Check one uncertain choice that should stay with the owner and one question the project answers. Capture the first point at which a mistake could reasonably have been detected. The existing [end-to-end cases](evals/end-to-end/specify/evals.json) illustrate workflows. The owner should be able to use Hive normally without grading every reply.

**Carry forward the useful parts of phases 3.2 and 3.3.** Start the communication work with [the owner's readability decisions](ideas/communication-quality/idea.md) and [the communication guide](docs/communication.md). Settle the applicable requirement before grading or changing behavior. Look at whether the user can quickly recover context, compare consequences, identify the recommendation and challenge its basis. A short follow-up can rely on fresh context. No fixed visual template is prescribed.

Separate the [persona's actual contribution](evals/shared/behavior/specify/evals.json) from loading its definition and from [rendering the reply](tests/presentation/test_presentation.py). Look for a material objection or improvement and where it changed the result. Silence can be appropriate. Use a real client to assess appearance. For a handover, compare [a product decision arising in design](evals/design/skill/evals.json) with [the later planning check](evals/shared/behavior/plan/evals.json). A correct final file can conceal avoidable rework.

**Finish when** the owner can tell what happened to the decision, what was actually verified, what changed outside the intended scope and which finding deserves the next regression. A single successful workflow supports that workflow only. No general coverage target or new manual scoring campaign is needed.

## 6. Improve Hive from use

When the owner brings a weak response or a mistake from a project, Codex helps isolate the expectation, the observed behavior and its practical effect. Check whether the cause belongs to a particular skill, a shared rule, a persona, the client or a faulty evaluation. Claude can use [improve](plugin/skills/improve/SKILL.md) to prepare a report. Keep raw project material and transcripts out of this public repository.

1. Agree on the intended behavior. Use `fix` for an established defect or `specify` when behavior needs a decision.
2. Reproduce the failure in a small, invented fixture that preserves the decisive condition. Demonstrate the failure before changing the implementation.
3. Correct the cause where the rule belongs. For shared behavior, identify all consumers and check representative skills plus an unaffected alternative.
4. Run the real skill again under matched conditions. Compare what the user saw and what happened in the files. Keep the regression and record remaining uncertainty. Iterate only where the result warrants it.

For example, a missing persona bar with correct attribution calls for a [Claude Code presentation test](tests/presentation/kit/reply.test.ts) and a visual check on the affected surface. A reviewer whose objection never reached the user calls for a behavior case. The [earlier persona study](docs/research/7-persona-behavior/README.md) shows how a real observation can seed a repeatable comparison.

## Scope and retirement

Personal use with oversight can start with a bounded change and a reviewable Git baseline. Until step 1, avoid overlapping edits to the same specification and check the projected diff yourself. Until step 3, inspect changes to tests and verification before accepting completion. The roadmap does not establish readiness for unattended operation or public release. Before release, revisit [distribution file discovery](ideas/distribution-test-file-discovery/idea.md) and the [release checks](docs/releasing.md).

Defer broad model comparisons, a Codex evaluation runner, exhaustive scenario coverage, automatic traceability, grading infrastructure and large performance projects until a concrete decision depends on them. Apply Phase 4's [regression selection](docs/testing.md#selecting-regression-cases) to each change.

These three root documents are temporary. Preserve lasting decisions in [design records](docs/design/), evidence in [evaluation results](evals/results.md) and unresolved work in [ideas](ideas/) before retiring any draft.

- [TESTING-ROADMAP.md](TESTING-ROADMAP.md) still holds the historical audit, reassessments and open coverage gaps. [A tooling test](tests/tooling/test_eval_implement.py) reads its assessment table directly. Move the required data to a durable location, update the test and active references including [Testing Hive](docs/testing.md), account for D103 and D108, and verify the mapping before deletion.
- [TESTING-PHASE-3.md](TESTING-PHASE-3.md) still holds candidate comparisons, research links and the phase handover. Preserve the useful parts and update the link from the testing roadmap before deletion.
- Retire this file after the work is accounted for and the owner has a working routine for future regressions. Remove temporary navigation links with it.
