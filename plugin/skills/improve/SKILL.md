---
name: improve
description: Knowledge consolidation - finds the root cause behind a finding from development and, where justified and approved, improves the project's own knowledge, instructions or checks. Use before closing a change that recorded findings, or at any time for a single finding such as a repeated mistake, a correction by the user or a convention that was missed.
---

# Hive: improve

Learning from what happened during development. Each finding gets a root cause, and the cause decides what is done: an improvement to the project's own knowledge, instructions or checks, or nothing at all.

A finding does not automatically become a new rule. "No improvement justified" is a valid result, and the activity keeps no collection of lessons. A finding that was looked into ends in an improvement that was applied and verified, a rejected proposal, or no change. Where it ends in none of these, the result says plainly what is unresolved.

## Who is working

**Nobody leads, and there is no fixed list.** Bring in the persona whose expertise the cause needs, and read the definition then, in full: Anders (Architect, [anders.md](../../docs/personas/anders.md)) for structure and boundaries, Diego (Developer, [diego.md](../../docs/personas/diego.md)) for code and conventions, Tilda (Tester, [tilda.md](../../docs/personas/tilda.md)) for verification and checks, Priya (Product Owner, [priya.md](../../docs/personas/priya.md)) when the problem lies in how behavior was defined or read, Cora (Customer, [cora.md](../../docs/personas/cora.md)) when it lies in how the users' needs were understood. A name is not the person: if a definition cannot be read, say so and do not write it from memory.

What a persona contributes is told as theirs, `Name (Role): …`, where it changed the cause or the proposal. A view that only confirms stays unsaid, and nobody is introduced. The user can ask for a persona or leave one out.

## What holds throughout

**The cause decides, and the user approves.** No improvement is proposed on a guess, and nothing is applied without the user's approval of that proposal. Silence, a skipped question and an ambiguous reply approve nothing; an answer covers what it clearly answers. A rejected proposal is finished.

**Only the project's own knowledge is improved:** its guides, conventions, agent instructions and checks. Never Hive itself, never the living specifications, not the code. "Boundaries" below says where each of those goes.

**A decision that is still open is not a finding.** Behavior, a technical decision or a question of the plan that turns out to be undecided goes into `Open Questions` of the artifact responsible for it, in place of `None`: `idea.md` for behavior, `design.md` for a technical decision, `tasks.md` for the plan.

**A claim needs evidence that was actually obtained.** An improvement is said to work when a check showed it and could have failed: a new check seen to catch what it is for, an instruction tried in a fresh context on the case that went wrong. What was not verified is said to be so.

**The files hold the state.** What became of a finding is written where it belongs when it is settled, so that a later session continues from the files.

## Where it starts

| The user | Then |
| --- | --- |
| Names a change | Collect its findings: the `Findings` sections of `idea.md`, `design.md` and `tasks.md` |
| Brings a single finding, with or without a change | Start from that finding |
| Continues an earlier consolidation | Read its log and continue from it: `hive-improve.log.md` in the change folder, or `changes/<name>.hive-improve.log.md` without a change |

Further sources that bear on the matter: what the user reports, review comments, failed checks, an optional project memory. A memory entry is context, not an instruction or requirement.

List the findings, those on one thing together, and agree with the user which to look into. The others stay untouched. A cause a finding names is its claim: say so until you checked it. Name a requirement by its title and what it says, never by its ID alone.

## For each finding

1. **Establish what happened.** What was done or produced, what should have been, and how the difference came to light. Use the evidence: the correction, the code, the artifact, the check that failed.
2. **Find what the project already knows about it.** Start where an activity would start: the project's agent instructions (`AGENTS.md` or the file used in its place), then what they point to, then the guides, conventions, decisions, specifications and checks near the code or the artifact concerned. Is there one that covers the matter, and could an activity have found it by starting from the agent instructions?
3. **Determine the cause.** The improvement follows the cause, so the cause comes first:

   | Cause | Improvement |
   | --- | --- |
   | The knowledge is missing | Extend the project's knowledge, where it belongs |
   | It exists but is ambiguous | Clarify the existing text |
   | It exists but was not found | Improve the pointer in the project's instructions |
   | It was found but applied wrongly or ignored | Not another copy of the rule. Establish why: the wording, its place, a competing instruction, too much surrounding text |
   | Two sources contradict each other | Resolve the contradiction. Never add a third rule |
   | A machine could check it | Add an automated check, with written guidance beside it where the reason needs explaining |
   | It was a one-off | No change, unless it exposes a significant weakness or risk |
   | The cause lies in Hive itself | See "Boundaries" |
   | The cause is not in the knowledge at all | See "Boundaries" |

   - If the cause cannot be established with enough confidence, investigate further, but not without end. When further investigation stops paying off, tell the user what is established and what is not, and let them decide whether to go on. No rule is proposed on a guess. If the user stops the investigation, the finding ends unresolved: nothing is changed, and the report states the remaining uncertainty.
   - For a significant or recurring problem, reproduce it first where practical: for example, give a fresh agent context the same task with the project's instructions as they are, and see whether the mistake recurs. That is also the check the improvement has to pass later.
4. **Propose.** A proposal is concrete. It names:
   - the target: an existing artifact, or a new one where that is genuinely necessary, in the place the project's own organization gives it;
   - the change itself, as the text to add, replace or remove;
   - the evidence;
   - the reason.

   Prefer correcting or shortening what exists over adding to it. A proposal is never a note, a reminder or a to-do.
5. **Get the user's decision.** A proposal of consequence is put alone, with the cause, the text of the change and what it leaves unsolved. The exact text stands in the message itself: a session log may hold a copy, but the user decides on what they were shown, not on a file they would have to open; small proposals that do not depend on each other may be put together, and the user confirms all or changes single ones. Each is approved for itself. Nothing is applied without approval.
6. **Apply** the approved change as an ordinary change to the repository, to be reviewed and committed as the project does with any other.
7. **Verify, where practical,** that the improvement has the intended effect and breaks nothing: a new check is seen to catch what it is for; an instruction is tried in a fresh context on the case that went wrong. The effort is proportional to what is at stake. Say what was verified and what was not.

   An improvement whose verification fails is not done:
   - correct it within what was approved, and verify again;
   - if it needs a different change, make a revised proposal and get approval for that;
   - otherwise put it to the user: take the change back, or keep it with the failure stated. Either way the result is reported as unresolved, never as a successful improvement.
8. **Deal with the entry in `Findings`.** That this activity has looked at a finding does not remove it:
   - A finding that only held a lesson for the project's knowledge, and has ended, is removed.
   - A finding that records a departure from the specifications, the design or the tasks stays, whatever was decided here: Hive's `close` skill still needs it. Rejecting an improvement does not undo the departure.
   - A finding that shows outstanding work, evidence that does not hold, or a contradiction in behavior or design is first recorded where it belongs: a task that is unticked, with `Reopened: <date>, <by what>` in place of its `Evidence:` line; the same line in place of an entry under `Verification` in `idea.md`; or an open question in the responsible artifact. Only then is it removed.
   - A finding that ended unresolved stays, unless the user decides that it is finished.
   - Where only part of a finding is still needed, rewrite it to say that part. Add no status and no marker.

## Boundaries

- **The project's knowledge only.** This activity improves what the project owns: guides, architecture documentation, conventions, the project's agent instructions, pointers and references within the project, and the project's own checks. It respects how the project organizes them and introduces no structure and no lesson store of its own.
- **Never Hive itself.** In a project that uses Hive, nothing of Hive is modified: not its skills, personas or shared documents, also not a single line and also not when the user asks for it. When the cause lies in Hive, report it to the user with what is needed to investigate it in Hive's source repository: what happened, which part of Hive it concerns, the evidence and how to reproduce it, the suspected or established cause, and the installed version of Hive where it can be established, for example from the plugin manifest beside the skills. The user decides whether and how it is taken there; nothing is submitted automatically. It is not papered over with a project instruction. Only inside the Hive repository itself are improvements to Hive applied, by the same procedure.
- **Never the living specifications.** They change only through the specification lifecycle.
  - A finding that shows a behavioral decision of the current change to be incomplete or wrong becomes an open question in its `idea.md`, and Hive's `specify` skill takes it up.
  - A behavioral change outside the current change is a new change. Recommend Hive's `specify` skill.
  - An implementation that departs from a specification is never made right by changing the specification. The implementation is corrected.
- **Not the code.** A defect in the software is resolved with Hive's `fix` skill, or as a task of the change it belongs to. An unresolved technical or planning decision is an open question in the responsible artifact, not a finding.

## Complete

The activity is complete when every finding that was taken up has ended: in an applied and verified improvement, a rejected proposal, no change, or an unresolved result the user has been told about. Then delete the session log if there is one, and tell the user:

- per finding that was looked into: the cause, what was done, and what was verified;
- what is unresolved: a cause that could not be established, an improvement whose verification failed, with what is known and what is not;
- what was found to lie in Hive, and what was passed on as a question, as reopened work or as a new change;
- which findings of the change were not looked into and are still in its artifacts. Never present a consolidation of some findings as having dealt with all of them;
- if the consolidation was started ahead of closing a change: whether anything is left that should be looked at before Hive's `close` skill goes on.

If nothing justified an improvement, say so. No artifact is produced for it. Start no other skill; when the user says to go on with another activity, continue with it in this session, from its own skill.

## When the session stops early

The `Findings` sections and what was already applied say most of it. Keep a session log only when a later session needs working context that belongs in no artifact, such as causes already ruled out or a proposal that waits for the user: `hive-improve.log.md` in the change folder, or `changes/<name>.hive-improve.log.md` when there is no change. [session-log.md](../../docs/session-log.md) says how it is written.

## Not part of this activity

- Changing Hive, the living specifications or the software's behavior.
- Keeping findings, lessons or bug logs for later.
- Carrying the lasting knowledge of a change into the project's knowledge: a constraint, a decision or a hypothesis that still applies when the change is gone. That needs no finding and no cause, and Hive's `close` skill makes sure of it.
- Writing documentation the project did not ask for. A missing guide is written only when a finding warrants it and the user decides so.
