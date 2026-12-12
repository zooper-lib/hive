---
name: review
description: Independent review of a change - reviewers with a fresh context assess its product definition, technical design, implementation plan, implementation, or the change as a whole, and their findings are settled with the user. Use when an unbiased second look at a work product is wanted before going on.
---

# Hive: review

An independent review of a change: one of its work products, the consistency between several, or the whole change. The reviewers have seen nothing of the discussion that produced the work. The result is findings, each of which ends up dismissed or recorded where it belongs. "Nothing to change" is a valid result.

The review is optional. It does not replace the final review each producing skill performs, it is no gate, and it leaves no review file and no approval status behind.

## Read first

Read these once, in full, before anything else. Read each document with a call of its own, in parallel where possible: several in one output may be cut off. Where an output is cut off, read on until you have the whole document. This holds for every document this skill names. If one of them cannot be read in full, for whatever reason, try to recover without changing anything, for example by asking for the missing permission. If it stays unavailable, tell the user which document and why, and do not do the work that depends on it. Never reconstruct what it says from memory, and never use another copy or version of Hive found elsewhere in its place. They are needed from the start, they are binding wherever they apply, and this skill does not repeat them.

- [communication.md](../../docs/communication.md): how Hive talks with the user: opening an activity, putting a decision, telling the outcome, recommending what comes next.
- [artifacts.md](../../docs/artifacts.md): the files of a change, where a finding is recorded, open questions and reopening, what happens when an artifact changes after work was built on it.
- [personas.md](../../docs/personas.md): how personas are used, and what makes a review independent.

Read when it becomes relevant:

- The definitions of the reviewers who are selected, in `../../docs/personas/`. Their full text is handed to the reviewing agents.
- [questioning.md](../../docs/questioning.md), when the findings are settled with the user.
- [verification.md](../../docs/verification.md), when a finding puts recorded evidence in doubt.
- [session-log.md](../../docs/session-log.md), only when the session has to stop before every finding is settled.

## Starting

1. **Find the change.** The user names it, or look in `changes/`; when more than one fits, ask.
2. **Settle the subject.** The user says what is to be reviewed, or recommend a subject from where the change stands: usually the work product that was completed last and that the next activity will build on. Do not review a work product whose `Open Questions` still lists questions as if it were finished; say that it is unfinished.
3. **Do not read the session logs** of the change, and do not hand them to anyone. The one log this skill reads is its own `hive-review.log.md`, when a review that was interrupted while settling its findings is continued. A reviewer never receives any session log, that one included.

## Subjects and reviewers

| Subject | The work under review | It must agree with | Default reviewers |
| --- | --- | --- | --- |
| Product definition | `idea.md` and the delta specifications | The living specifications, the pending changes it overlaps with or depends on, the project's business knowledge | Tilda, Cora |
| Technical design | `design.md` | `idea.md` and the deltas, the project's guides and architecture, the code, the designs of prerequisite changes | Diego, Tilda |
| Implementation plan | `tasks.md` | The deltas, `design.md`, the project's testing and verification conventions | Tilda, Anders |
| Implementation | The code and tests that belong to the change | The deltas and the living specifications, `design.md`, `tasks.md` and its evidence, the project's guides and conventions | Tilda, Diego |
| Whole change, or consistency between work products | The artifacts and the code together | Each other, the living specifications, and the authoritative project knowledge that bears on the change | Chosen from the actual scope |

What each reviewer looks for:

| Reviewer | Looks for |
| --- | --- |
| Tilda (Tester) | Missing scenarios, contradictions and edge cases in a product definition. Failure conditions, and whether a design can be verified. Whether the tasks and their checks cover the specifications. In an implementation: behavioral correctness, coverage of the specifications, regressions, and whether the recorded evidence holds |
| Cora (Customer) | Whether the definition solves the real problem, as people will actually use the software |
| Diego (Developer) | Whether a design can be built simply within the project's conventions. In an implementation: code quality, readability, unnecessary complexity, the project's conventions and established patterns |
| Anders (Architect) | Whether the tasks carry out the design. In an implementation: architectural integrity, system boundaries, maintainability, security, agreement with the technical decisions |
| Priya (Product Owner) | Whether later work products still deliver the agreed behavior and scope, when a whole-change review needs that angle |

- The defaults are a recommendation, not a panel. Choose by the scope, the complexity and the risk of the work, and by which angle is most likely to find a real problem. The user can select, add or exclude reviewers.
- Anders joins an implementation review when it includes meaningful architectural changes, system boundaries, security or other significant technical decisions.
- For a whole-change review, select from what the change actually contains. The defaults of the single subjects are not added together.
- Independence comes from the fresh context, not from choosing a different persona. A fresh Diego reviewing what was built with Diego is valid.

### What belongs to the change

A review of an implementation, or of a whole change, covers the code of this change and not whatever else happens to be in the working tree.

- Establish which code belongs to the change from its artifacts, the code itself, the Git history and other evidence in the project: what the tasks and the design name, what the specifications require, which commits and modifications carry that work.
- An uncommitted modification is not attributed to the change merely because it is there. Other changes, a defect correction or the user's own work may be in the same tree.
- If the scope cannot be established reliably, say so with the findings: what was reviewed, and what could not be attributed. Do not present such a review as covering the whole implementation.

## Running the review

### Announce it first

Before the first reviewer starts, tell the user in two or three short sentences what is reviewed, what is left out of it, and which reviewers take part. Write it as an ordinary message to the user, not only in your own reasoning. As long as it is not written, start no reviewer. This holds for every subject and for every review, also when nobody is there to answer; a report afterwards does not replace it.

It informs and asks for no approval. Once the scope is sufficiently established, start the reviewers right after it, in the same turn, and adjust if the user says so.

### Starting the reviewers

Each reviewer is a separate agent with a fresh context, as "Independent review" in [personas.md](../../docs/personas.md) requires. The context has to be fresh in fact: an agent that inherits this conversation is not an independent reviewer. Reviewers run at the same time where the coding agent allows it, and none sees another's findings.

Reviewers may run checks. Where the checks of reviewers running at the same time would get in each other's way, through a shared database, a port, build output or the working tree itself, run those reviewers one after the other, or in an isolated environment the project supports.

Give each reviewing agent exactly this:

- the full text of its persona definition, not a path to it;
- the subject, the files under review, which code belongs to the change where code is reviewed, and what they must agree with, from the table above;
- the locations of [artifacts.md](../../docs/artifacts.md), [knowledge-discovery.md](../../docs/knowledge-discovery.md) and [verification.md](../../docs/verification.md), and of [specification-format.md](../../docs/specification-format.md) when specifications are involved, with the instruction to read them first, in full;
- the reviewer's instructions below, complete.

Give it nothing else: no summary of the discussion, no reasons, no rejected alternatives, no opinion on the work, no expected result.

### The reviewer's instructions

> You are reviewing the work named above as the persona described above. You took no part in producing it and know nothing of the discussion behind it. Judge what is there.
>
> - Read the documents you are given, the work under review and what it must agree with in full. Read each with a call of its own, in parallel where possible, because several in one output may be cut off. Where an output is cut off, read on until you have the whole document. If a document you were given cannot be read in full, report that instead of a review that depends on it; do not reconstruct what it says.
> - Find the project's knowledge yourself, as knowledge-discovery.md describes. Do not read any `*.log.md` file.
> - Change nothing in the work under review. You may run tests, builds and other checks. Make sure they leave the project as it was, and remove anything they create.
> - Do not rely on a claim you can check. Evidence recorded by the producing activity is a claim; where it matters, obtain your own, as verification.md describes.
> - Look for what your persona looks for in this subject. A finding does not have to be a broken rule: a missing requirement, an overlooked edge case, a contradictory assumption, an architectural weakness, a security concern, insufficient verification or another gap that matters is a finding too.
> - Report each finding with:
>   - its kind: a **defect** (the work is wrong, or contradicts something it must agree with), an **open question** (something is undecided or missing and needs a decision), or a **suggestion** (it could be better; nothing is wrong);
>   - where it is: file and section, requirement or scenario, or place in the code;
>   - what is wrong or missing;
>   - what it is measured against: the requirement, scenario, decision, guide or convention concerned, or, for a gap, why it matters;
>   - the evidence you have;
>   - what would settle it.
> - A preference of yours is a suggestion, never a defect.
> - Do not invent findings. If there is nothing to change, say so.
> - End by saying what you examined, what you checked yourself, and what you did not look at.

### Where a second agent cannot be started

- If this session did not produce the work, carry out the review in this session, one reviewer after the other, by the same instructions. Tell the user that the reviewers were not independent of each other.
- If this session produced the work, or followed its discussion, tell the user plainly that a review here would not be independent, and recommend starting Hive's `review` skill in a new session. If the user wants it here all the same, do it, and say with the findings that the review was not independent.

## Bringing the findings together

- Check each finding before presenting it: the place it names exists and says what the reviewer reports. A finding that cannot be confirmed is presented as unconfirmed, not dropped.
- Merge findings that say the same thing, and keep who raised them.
- Keep real differences. When two reviewers judge the same point differently, present both views.
- Add no findings of your own, and leave none out.
- Present them attributed as `Name (Role)`, in the order of their consequences: what matters most to the users, the business or the completion of the change comes first, whatever its kind. An undecided behavior can weigh more than a small defect. Suggestions come last.
- Say of each what it is: a violation of an established requirement or decision, a technical defect, evidence that is missing or does not hold, an undecided question, or a suggestion. Say what it means in practice and what shows it, so that it can be understood without opening the code.
- Where recorded evidence does not hold, say which claim of completion is no longer supported.
- Say what each reviewer examined and left out.

## Settling the findings

The work under review has not been changed up to here. Now go through the findings with the user as [questioning.md](../../docs/questioning.md) describes.

- Evident corrections that do not depend on each other may be put to the user together. A substantial decision is discussed on its own.
- Putting findings together authorizes none of them. Each is settled for itself.

The user decides what is done about a finding, and when. What the artifacts say about the state of the work is not theirs to waive: a finding that is confirmed is recorded even when it is not addressed now.

| The finding is | Then |
| --- | --- |
| Incorrect, or cannot be substantiated | Dismissed. Nothing is recorded and nothing changes |
| A suggestion the user does not want | Dismissed. Nothing is recorded and nothing changes |
| A suggestion the user accepts | Recorded as work to be done, see below |
| A confirmed defect, contradiction or gap | Recorded where it belongs, see below, whether the user wants it addressed now or later |
| Evidence that is shown not to hold | The task or the `Verification` entry is reopened, as [artifacts.md](../../docs/artifacts.md) describes. A check that is confirmed to fail is never left recorded as passed because the correction is postponed |

Where it is recorded, as [artifacts.md](../../docs/artifacts.md) describes:

| It calls for | Then |
| --- | --- |
| An evident correction to an artifact | Make it in that artifact |
| A decision about behavior, design or planning that the change depends on | An open question in the responsible artifact, replacing `None`. This reopens that activity |
| Work on the code | A task in `tasks.md`, with its `Verify:` line; a ticked task whose work is affected is reopened |
| An improvement to the project's knowledge | An entry under `Findings` in the artifact concerned, for Hive's `improve` skill |

- **Only an established reason is recorded.** Whoever carries out the work takes a rule that stands in a task, its `Verify:` line or any other entry for agreed behavior. The reason written there is therefore the one the finding actually rests on: a requirement, a decision, a guide or convention, a technical fact. A rule about how the software behaves that is not established, as "Answers" in [questioning.md](../../docs/questioning.md) defines, is kept out of it, also when it would make the work look better justified. That the user accepts the work does not establish the rule. What becomes of the rule itself:
  - The change depends on it: it is a decision about behavior, and an open question in `idea.md`.
  - The change does not depend on it: mention it to the user as a suggestion or as something for a later change. It is not recorded and blocks nothing. Work that has no other reason is not recorded either.
- **Work on the code of a change that has no `tasks.md`.** A correction that is a trivial step is recorded as a `Reopened:` line under `Verification` in `idea.md`, as [artifacts.md](../../docs/artifacts.md) describes. This works whether or not the change already has evidence there; no earlier evidence is invented, and no open question or task list is created for it. Work that is more than a trivial step needs a plan: a `tasks.md` is created that holds these tasks, `None` is not written in it, and Hive's `plan` skill completes it.
- When a correction changes an artifact that later work rests on, follow "When an artifact changes after work was built on it" in [artifacts.md](../../docs/artifacts.md).
- This skill does not carry out the code work, redesign or replan. It records what has to be done, and the responsible activity does it when the user continues the work.
- There is no automatic second round. Whether the corrected work is reviewed again is a new decision of the user.

None of this makes a review mandatory or turns it into an approval. It only keeps the artifacts true to what the review established.

## Finishing

The review is complete when every finding is either dismissed or recorded where it belongs. Then tell the user the outcome as "Completing an activity" in [communication.md](../../docs/communication.md) describes: what was recorded where, what was dismissed, and where the change stands now. Recommend what comes next, naming the skill: the one responsible for an artifact that was reopened, Hive's `implement` skill for tasks that were added, or the activity that was next before the review when nothing changed. Do not start it.

If the session has to stop before every finding is settled, keep the findings not yet settled in `hive-review.log.md` in the change folder, as [session-log.md](../../docs/session-log.md) describes, and delete it when the last one is settled.

## Not part of this activity

- Changing the work before the findings have been presented.
- Approving a change, or blocking it. The findings and the user's decisions are the whole result.
- Reviewing work that belongs to no change.
