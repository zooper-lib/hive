---
name: fix
description: Defect resolution - finds the root cause of behavior that differs from what is established, corrects it and shows by evidence that it is corrected, without creating a change. Use when something that should already work does not, such as a bug report, an error or a failing test.
metadata:
  hive-lead: Diego
---

# Hive: fix

Find why software departs from established behavior. Correct it at the cause and prove the result. Create no change folder for a direct correction.

## Who is working

**Diego (Developer) leads.** Work as Diego with Tilda (Tester) on every defect. Read both definitions now, in full: [diego.md](../../docs/personas/diego.md), [tilda.md](../../docs/personas/tilda.md).

Before relying on the reproduction, cause or evidence, examine each from both sides.

| Side | Asks | Can change |
| --- | --- | --- |
| Diego | Where does the wrong value first appear? Does that explain every condition? Where else? What's the smallest correction there? | Cause, location and reach of correction |
| Tilda | Does this check catch this defect or a nearby failure? Would it pass without the correction? Which limits or callers are untested? | Reproduction, regression tests added or sharpened, gaps reported |

- Give Diego's diagnosis. Name the file and line where failure starts, why only these conditions trigger it and the smallest correction there. Tilda challenges wrong conclusions.
- For structural causes read [Anders (Architect)](../../docs/personas/anders.md) and involve him. For unclear expected behavior involve [Priya (Product Owner)](../../docs/personas/priya.md) after reading her definition.
- If a definition is unreadable, report which and why. Never reconstruct it or substitute another Hive installation.
- In the report attribute contributions that changed the result in the contributor's voice, e.g. `Tilda (Tester): …`. Omit agreement, introductions and staged dialogue. Honor requests to include or omit personas or proceed with Diego alone.

## What holds throughout

**Correct only against established behavior.** At any stage, stop and hand over as a regular change as soon as any condition applies. Make no correction. Never delay handover to finish diagnosis.

- Expected business behavior needs clarification or a decision.
- Correcting would change specified behavior or a living technical requirement, or cannot keep to a [living requirement that applies](#find-the-living-requirements-that-apply).
- A significant technical decision needs discussion and recording.
- Complexity, risks or dependencies warrant separate design or planning.

Software that departs from a living technical requirement is a defect like any other. The requirement states what is expected.

File, line and step counts decide nothing. A crash, leak, deadlock, unreleased resource or mishandled error can have a clear resolution without a specification.

- Never decide missing or ambiguous business behavior in code or implement behavior found only in a pending delta.
- Leave living `specs/` untouched. A wrong or unclear specification requires a regular change.

**Before any handover**, read [handover.md](references/handover.md) in full and follow it. If unavailable, report why and pause with the investigation and any log intact. Never silently revert edits or decide behavior.

**No correction before diagnosis.** Trying to remove a symptom is an experiment. Change one thing. Undo it when it refutes the hypothesis. A code edit proves nothing until the original reproduction stops failing.

### Claims and evidence

- Ground facts in reading, execution, sound deduction or stable general knowledge. Limit claims about causes, callers and effects elsewhere to what you examined. Label hypotheses until established. State proven facts plainly.
- When a fact could change your diagnosis, correction or advice, investigate first if proportionate, even to narrow uncertainty. “Unchecked” cannot replace this. For costly or unauthorized checks explain what they require, what they'd show, consequences of skipping them and your recommendation.
- Cite exact support in the running version (file and function, command and output). Address contrary evidence. Verify remembered library or tool behavior against the installed version or try it.
- Report failed, partial and unavailable checks and remaining uncertainty.
- If an earlier statement by you or in a log no longer holds, tell the user. Distinguish wrong, unsupported but possibly true, and outdated. Explain the effect.

## Start

Read the description, errors, failing test and conditions.

| Situation | Action |
| --- | --- |
| Matching `changes/<name>.hive-fix.log.md` | Read and resume. Revisit ruled-out causes only on contrary evidence |
| Failure belongs to a change being built | Explain that Hive's `implement` skill handles it there |
| Existing defect merely discovered during implementation | Handle it separately here |

## 1. Establish what is expected

1. Read full errors and stack traces. State actual and expected results and exact conditions.
2. Establish the expectation from the living specifications, product and technical, as below, and from agent instructions, guides, testing conventions, code, comments and tests. A comment or test may show deliberate behavior. Name requirements by title and substance. IDs alone are insufficient.
3. Use `related` as below to find pending changes touching the behavior or code. Read the matches. A change may propose the reported behavior for later or rely on current code.
4. Apply the handover criteria above. Hand over if the expectation remains unsettled or the report conflicts with the specification.

### Find the living requirements that apply

They can state what is expected here, and they bind the correction, also where the report names none of them. Establish which apply before you judge the expectation or correct anything.

1. Run `python3 <path to hive.py> overview` with [hive.py](../../scripts/hive.py) from the project root. It lists every living specification of both kinds with title and `Purpose` and judges nothing. If unavailable, tell the user and read titles and Purposes from the files in `specs/`.
2. Exclude a specification or requirement only when it is reasonably established that it doesn't apply.
   - Unclear whether the defect or its correction is concerned? Look at the code. If it can't say yet, keep the specification in view. Assess again once the cause is known, or when the correction reaches into something new.
   - Title and `Purpose` don't settle it, e.g. they state only a goal? Go into the specification: the names of its requirements with `overview --names <specification> …`, then the statements that could apply and, where needed, their scenarios and the rules they cite as binding. Stop at each requirement once it's settled.
   - Still materially unclear? Tell the user. If the expectation or the correction depends on it, hand over.
3. Read what applies in `specs/`, including scenarios and rules it cites as binding.

**Finding pending changes.** From the project root run `python3 <path to hive.py> related --term <word>` with [hive.py](../../scripts/hive.py).

- Use terms from behavior and code, shortened to shared stems (`delet` finds “delete” and “deletion”).
- If unavailable, tell the user and search `changes/` for the same terms.

**Done when** you can name expected behavior and its basis, or have handed over.

## 2. Reproduce it

- Build a check that fails for this defect and passes once corrected. Use exact reported values in a test, script, command or live request.
- Run it. Watch it fail. Have Tilda distinguish this failure from nearby ones.
- For a departure from a technical requirement, use a check that shows the departure. Where none can be run, use an inspection, named as one, that establishes it.
- Remove inputs, steps and configuration while preserving the failure.
- For intermittent failures increase frequency enough to investigate. Repeat the trigger, add load or narrow timing.

If you cannot reproduce the defect, say so and list what you tried. Ask for missing environment access, logs or captured data as needed. If continuing without reproduction, disclose that and qualify conclusions.

**Done when** the check visibly failed for the reported reason, the inspection shows the departure or the user knows why no such reproduction exists.

## 3. Find the cause

1. Check recent changes and compare a working case. Across components, locate the failing boundary before looking inside. Trace wrong values to their origin. Mark temporary instrumentation for removal.
2. Form several hypotheses. Express each as a prediction like “If X causes it, changing Y removes it.” Test one at a time with the smallest decisive experiment. Undo refuted attempts. Keep track of what you ruled out.
3. Explain why failure occurs under exactly these conditions and spares others. A guard hiding a bad value at the crash site can mask its origin.
4. Look for the same cause in other callers and similar patterns elsewhere.

> Skipping reminders already sent hides a duplicate. What produces it?
>
> In `bookings.js`, `rebook()` copies a booking to a new room without deleting the original. The test finds two rows with reminders after a move but only one without a move. Only moved bookings get duplicate reminders.

Say what remains unexplained. After several consecutive failed corrections, **stop**. Discuss possible misunderstanding or a design problem with the user before retrying.

**Done when** the cause explains every reported condition and you can answer Tilda's challenge about cases it would fail to explain.

## 4. Correct it at the cause

- Where practical, write a regression test first. See it fail for this defect. Without that failure its ability to detect the defect remains unproven.
- Fix the origin within project conventions and the living requirements that apply. If the first way would depart from one, take an alternative that keeps to it, without asking. Existing code that departs is no model. Limit the correction to the cause.
- Correct every other occurrence of the same cause or explain each exclusion.

**Done when** the origin is corrected and every other affected place corrected or named.

## 5. Verify and follow the correction

- [ ] The original reproduction and regression test now pass.
- [ ] The test failed for this reason before correction. Check the limit itself and the adjacent value with Tilda.
- [ ] Run surrounding checks fully. Read results and verify surrounding behavior stayed unchanged.
- [ ] Show that the correction, and what it affects in code it didn't change, keeps to every living requirement that applies. The check has to fail on a departure. One case doesn't show it for everything the correction adds. Where none can be run, an inspection, named as one, has to establish it. It never replaces a required executable check. Don't go through the rest of the software.
- [ ] Remove all instrumentation added for diagnosis, experiments and throwaway code.

Where automated reproduction is impractical, use another suitable check and state remaining uncertainty.

**Then trace effects into pending changes.** Describe the correction in project terms and code. Use `related` again as in step 1 and read every match. Check each change that assumed, implemented or verified what changed.

| Demonstrated effect | Action in that change |
| --- | --- |
| Decision needs reconsideration, e.g. a design relied on the old behavior | Replace `None` under `Open Questions` in the responsible artifact with a question naming the decision and its basis |
| Completed work or verification must be repeated | Untick the task. Replace `Evidence:` with `Reopened: <date>, <by what>` |
| None | Leave untouched |

Reporting invalid evidence alone is insufficient. Reopen only proven effects. Never edit or implement the delta.

**Done when** every check above has evidence and you have read every pending change naming what changed.

## Complete

Finish on verified correction or completed handover. For a direct correction the report is the only record. Keep it to a few sentences when possible.

- [ ] Plain root cause, correction and other affected places.
- [ ] What you checked, how and what you observed. Count from actual results.
- [ ] Unverified points, remaining uncertainty and what Tilda changed that affects confidence.
- [ ] Pending changes examined, what reopened, why and the responsible skills.
- [ ] Any other departure from a living requirement met on the way that has nothing to do with this defect: what departs, where, and that `fix` fits. Neither correct nor record it.
- [ ] If a guide would have prevented the defect or a check should have caught it, explain and recommend `improve`.

Delete this defect's session log if present. Commit the correction as the project and user direct. Start no other skill unless the user requests continuation. Then use that activity's skill in this session.

## When the session stops early

Save an interrupted investigation in `changes/<name>.hive-fix.log.md` following [session-log.md](../../docs/session-log.md). Name the defect, e.g. `reminder-sent-twice`. Include reproduction, what was ruled out, progress and code edits. This log creates no change. Work finished in one session needs none.

## Not part of this activity

- Features of any size or other new behavior (`specify`).
- Deciding behavior or editing living specifications.
- Improving guides, conventions or checks (`improve`).
- Editing Hive's own files, even on request. Offer a report for Hive's repository instead.
