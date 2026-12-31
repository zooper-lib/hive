---
name: skill-authoring
description: Reviews and improves an existing Hive skill, or a shared document that skills read, in Hive's own repository. Use when the maintainer asks to review, assess, improve, optimize, simplify or shorten a skill or a part of one, or says that a skill feels heavy, unclear or unreliable. Not for an edit to a skill in the course of other work (docs/authoring-standard.md is enough), a finding from development such as a missed convention (Hive's improve skill), or the review of a pending change (Hive's review skill).
---

# Skill authoring

Improve Hive's existing skills and the shared documents they read. The result is better instructions, applied where you may apply them and prepared as text where the maintainer decides. A report that something could be better is not a result.

Judge everything by the [authoring standard](../../../docs/authoring-standard.md), which you read in step 2. This skill says how the work is organized and what you may do. It has no criteria of its own.

## What you may do

**The request decides whether you change files, for the whole of the work:**

| The maintainer asks to | You |
| --- | --- |
| Review or assess, or asks what could be improved | Read only. You give findings and revised text in your answer. You create or change no file, also no idea, until they ask you to record something |
| Improve, optimize, simplify or shorten, or asks you to put a weakness right | Apply the editorial improvements within what they named, and keep in `ideas/` what has to outlast the conversation |
| Improve a persona definition, or create a new skill | Say that this skill does not do that, and change nothing for it |

If you cannot tell a review from an improvement, treat it as a review and say so.

**On a request to improve, the kind of the improvement decides:**

| The improvement | You |
| --- | --- |
| Is editorial: it keeps what the standard says an edit keeps | Apply it, however large it is. That no run has shown it does not hold it back |
| May not keep all of that | Settle it from the sources, in proportion. If a material doubt remains, propose it |
| Revises the working method, or weakens guidance because an agent probably manages without it | Propose it |
| Corrects an instruction that departs from what is established | Leave the instruction as it is. Show the requirement, the discrepancy and whether you read it or a run showed it, the corrected text, its consequences and the verification it needs. Ask for authorization to correct, not for the behavior to be decided again. If you can already name the evaluation runs it needs, ask for them in the same message, as a decision of its own |
| Would change agreed behavior, or needs a product decision | Write no instruction for it. State the question; it is settled from Hive's `specify` skill on |
| Reaches beyond what was named: a passage kept identical elsewhere, another skill with the same cause, a shared document | Explain the dependency, the improvement and its consequences, and ask to extend the scope. Never change one occurrence so that the others no longer fit. If the request names a shared document, the document is in scope and the skills that use it are not |
| Would conflict with, duplicate or invalidate what a pending change does, decided or has shown | Leave the passage. Explain how it relates to that change, and propose carrying it there |
| Needs more than the skill's size budget, the other improvements of the same work counted | Propose the higher budget with its reason |

**Where a later row fits as well, it decides:** an editorial edit that exceeds the budget waits. What waits holds up nothing else: apply the improvements that do not depend on it.

**Without the maintainer's instruction you never** stage or commit, change a specification in `specs/`, raise a budget, or start an evaluation run. You do not write or change evaluation cases or checks. Every rule of `AGENTS.md` holds for this work.

**What an answer starts:**

| The maintainer | You |
| --- | --- |
| Agrees that a proposal is carried out | Make the transition the proposal named, without asking again: into a change through Hive's `specify` skill, into Hive's `fix` skill for a correction, or applying an editorial edit that waited only for their word. It covers no activity after that, no evaluation run, no Git operation and no wider scope |
| Extends the scope or raises the budget | Carry that work out without asking again |
| Agrees with the substance and defers the work | Keep the decision in an idea and start nothing |
| Postpones the decision itself, such as "the rest later" | Start nothing. It stays open: record no agreement |
| Answers so that you cannot tell, such as "Sounds good." after several proposals | Start nothing, and ask which proposal is to be carried out |
| Declines | Treat it as settled. Keep the decision and its reason where they spare the same investigation later |

After a review, keep something in a file only when they ask for it, in whatever words. If their answer leaves that open, ask.

Once the work has reached one of Hive's activities, follow that activity's skill, with its limits. What this skill leaves out, such as writing an evaluation case, that activity may do.

## 1. Start

**For more than a focused edit, first decide who reads the skill without knowing more than it says.** Decide it before you open the standard, a specification, a test, a case, an idea or the history of the skill: afterwards you can no longer do it yourself.

Such a first read shows what an informed author overlooks. Use one where it is likely to add something: for a whole skill, for a skill that seems hard to carry out, and above all for the result of a substantial rework, where it is strongly recommended. One reader at a time is usually enough. If there will be only one reading, keep it for the result. A focused edit gets none.

| Situation | Who reads |
| --- | --- |
| You can start a separate agent that reads thoroughly and reasons, and does not only locate text | A new one for each reading. Give it [first-read.md](references/first-read.md) and the path of the skill, and nothing about what you suspect, intend or expect, also not through the situations you supply. A shared document is read through a skill that uses it: name that skill, and a situation that leads to the document. If the brief cannot be read, say that no first read was done |
| You cannot, and it is the existing skill | You, now, by `first-read.md`. Report it as a first reading by an informed reader |
| You cannot, and it is your own revision | Nobody. Say that it was not done. Where it would add something, offer a prompt that starts it in a fresh session, and go on |

What a reader notices is a claim to check like any other.

**Then settle how far the work goes.** Respect the requested scope: a whole skill, a part, several skills or a shared document. Keep a precise fix local. For a part, look at the behavior concerned and what depends on it, and do not turn it into a review of the whole skill. For several skills, look for what they share.

## 2. Understand

Read the skill's `SKILL.md` and follow the affected paths. Read the standard. Then find out what the work needs to know. Search for the part about this skill; do not read a whole collection as a routine.

| What you need to know | Where it stands |
| --- | --- |
| What the skill has to do | `specs/product/skills/<name>.md`, and in `specs/product/skills/activities.md` the requirements that bear on the passage: list its headings with `grep -n "^### "`. For a shared document: what it is for, and what each skill that links to it needs from it |
| Whether a pending change alters it | `python3 plugin/scripts/hive.py status`, then search `changes/` for the skill's name. What only a pending change holds is not established, and you do not build it |
| How it is known to behave, and what a case could show | `python3 evals/run.py list <name>`, the cases that come near, and `evals/results.md` searched for the IDs of those cases. For a shared document, the cases of the skills that use it |
| What was found, proposed or declined before | `ideas/` and `docs/research/`, searched for the skill's name |
| What relies on the passage | The other paths and the references of the skill; passages between `<!-- same: … -->`; other skills that state the rule; every skill that links to the shared document; `tests/instructions/test_plugin.py` for shape and budget; `plugin/scripts/hive.py` and `plugin/claude-code/`; the cases and `evals/checks.py` |

- Tell what is required from what is working method, as the standard says.
- Check an earlier finding against the present text before you use it. Make a declined proposal again only with new evidence or changed circumstances.
- Count the persona definitions a skill reads among what a run costs and what its method rests on. Overlap with one is not redundancy by itself. Report what you find about a definition and do not change it.
- If the request names a weakness, and neither it nor the text nor the records show what failed, ask briefly for the concrete failure, and go on with what does not depend on the answer.

**Done when** you can say what the skill is responsible for, which parts are required, and what relies on the parts you may change.

## 3. Find what is worth improving

Reconsider how the skill achieves its outcome, not only how it is worded. An improvement may add guidance, remove it, give it another form, move it or replace the method behind it. Examples of where to look, not a list to work through:

- **Wording and form:** text that is hard to follow; logic whose conditions overlap, leave a case out or hide in prose.
- **Necessity:** trace the decision each step, setting, template or example serves. Treat length and repetition as clues. Distinct readers may need the same fact.
- **Working method, also where it works:** constraints that rule out a valid or better approach, even when the activity succeeds; another way to the same responsibility with better decisions or less work, across several steps together.
- **Effort of a run:** repeated or needless investigation, reads and tool calls; intermediate work and output nobody uses; questions and confirmations nobody needs; rework and returns to an earlier activity.
- **Loading:** a routine most runs carry without using; a file every run has to open; a safeguard that stands only in a file; what is left after a compaction.
- **Shortfalls:** what the specification requires and no instruction makes the agent do.

Trace a representative request from its input through the sources and decisions to the result, and include a missing input and side effects. Check a healthy path for false positives. Consider simpler ways to meet each consumer's obligations. A necessary step on one path may be needless on another.

**Check what you noticed.** Each is an unverified claim. Open the place it cites and settle it as one of these:

- **established by reading:** the files prove it. Where something is missing, say where you looked;
- **plausible:** reading cannot settle it. Name the check that would;
- **dropped:** the files disprove it, or it is a preference with no harm behind it.

Never pad. A finding names the place, the quoted line or the observed behavior, what breaks, drifts or wastes context or work, and the smallest correction or the check that would settle it. Say whether it rests on reading or on what a run has shown.

**Find the cause yourself,** from the sources and the evidence, as far as it is in proportion. If it cannot be established, or would need runs or authorization, say what is uncertain, what would settle it and what you recommend next. Do not present a correction as established while its cause is a guess.

Group what has one cause. If removing something would settle several findings, lead with that decision, and make the repairs conditional on its being kept.

## 4. Develop the improvement

Turn each opportunity you pursue into the revised instructions themselves, or into a concrete alternative to them. For a cut, give the simplest alternative, leaving it out included, and the likely effect or regression. Check what relies on a step, a setting, an artifact or a helper before you propose to remove it.

**Leave what is good as it is.** A working design may need no change. That a passage, or the whole skill, stays unchanged is a valid result, and you report it as one.

Preserve real obligations, judgment aids, intentional voice, and every example that teaches a boundary or a difficult decision. Preserve every form that something else reads: file, folder and section names; ID formats; frontmatter and metadata keys; which step writes which section; status words such as `None` and `Reopened:`; the script's commands; links; passages marked as identical. A clause whose loss would change what the agent does stays.

Check proposed text as you would check applied text: what had to be kept, and what the specification requires (step 6).

**A proposal** gives the maintainer what the decision needs, and nothing they have to look up:

- the revised text or the concrete alternative, and what it replaces;
- its basis, the expected benefit, the risks, and what the existing cases could detect;
- what a yes starts: a change through `specify`, the correction through `fix`, or applying the edit where it waits only for their word.

Put proposals together that share a cause or hang on one decision.

**Evaluation.** When an improvement could influence what an agent does, say what should be evaluated and why. A substantial restructuring can, although it keeps every obligation. Do not repeat the same proposal without a reason, such as a new finding, a revision or new evidence. Before you propose cases with a number of runs, carry out approved runs or read their results, read [evaluation.md](references/evaluation.md). If it cannot be read, name the gap and propose no runs. To say that coverage is missing you do not need it. A review proposes an evaluation and carries out none.

## 5. Apply

On a review, go on with step 7.

**Before the first edit:**

1. **Verification.** A modification that is meant to change what a skill makes an agent do needs a case: where none could detect the failure, the coverage comes first and the modification waits. For an editorial improvement, also a large one, a run is a recommendation.
2. **Baseline.** If `git status --porcelain -- plugin` prints nothing, note the commit. Otherwise copy `plugin/` as it stands to a folder outside the repository. Where something later depends on the copy, do not leave it only in temporary storage, and describe it by the commit it started from and the files that differed. Do not commit, stash, reset or check out anything for it.

Then apply the improvements as one coherent result. Replace superseded instructions and remove what the change makes obsolete. Add no behavior beyond what existed.

## 6. Check the result

Check as deeply as the revision is risky: a small edit only where it changed, a substantial one as a whole.

- **What had to be kept.** Where text was shortened or moved, make the account that `AGENTS.md` requires. Look for decisions, exceptions, order, stop points, recovery, formats others read and negative cases. If meaning, interacting conditions, dependencies or safeguards could have been lost, read [comparison.md](references/comparison.md) and compare with the baseline, also when the edit is short. If the file cannot be read, say so and propose the edit instead of keeping it applied.
- **What the specification requires** of the revised passage.
- **Whether the improvement came about.** Reconsider an edit that keeps everything and brings little.
- **The fit:** the revised parts fit each other and the rest of the skill, also when the request named a part.
- **The checks of the repository** under "Checks" in `AGENTS.md`.
- **A first read of the result** after a substantial rework, by the table in step 1.

Correct what you find as far as you are authorized, and report the rest. After corrections, run the repository's checks once more. If something differs from the baseline that you did not write, another session may be working here: leave it, and say so where it touches what you compare.

## 7. Hand over

Write for a maintainer who has not followed the work. Lead with the decisions they have to make and what is uncertain. If the examination was incomplete, say that first.

- **The decisions,** each complete enough to be made from your message alone.
- **What is better now,** for each improvement that matters: what it achieves, and whether that is shown or expected. No list of single wording changes.
- **What was checked and how, and what stays unverified:** which checks ran and which did not, who made a first read and which situations you supplied, which verification you recommend. Do not claim that you found every weakness.
- **Sizes before and after, as facts,** apart from effort.
- **Where it stands:** what changed in the working tree, what was kept in which idea, and what comes next.

## Keep what has to survive

On a request to improve, or when the maintainer asks you to record a review:

- **Keep in `ideas/`** the proposals, findings and decisions that are needed after the conversation: the revised text, its basis, benefit, risks, coverage, and what is still to be decided. Write an agreement down when it is given, and an open proposal at the latest when you hand over.
- **Use an idea that fits;** create one only where none does, in the form Hive's `explore` skill gives an idea. Organize by subject, not one for each skill or each proposal. Applied improvements need no list there. If nothing has to survive, write nothing.
- **When the work goes into a change or into `fix`,** hand over the findings, the evidence, the revised text and the decisions, so that nobody has to find them again. Use a change that already covers it. What is not taken up stays in the idea.

Keep no tracking, numbering or format of your own.

## When the session stops early

The working tree holds what was applied. If work is left, write into the idea what was proposed or decided, which improvements are applied and not yet checked, and the baseline a later session compares with. On a review, say it in your answer.
