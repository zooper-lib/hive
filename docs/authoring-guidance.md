# Authoring guidance

For the difficult cases behind the [authoring standard](authoring-standard.md). The standard decides. This file applies its criteria in more depth, one section for each point the standard sends you to, and sets no requirement of its own. Read the section you were sent to; for a rework of a whole skill, read the file.

The passages quoted from Hive's skills were read in December 2026. They illustrate a point and are no approved rewrites.

## How much to prescribe

Applies "When you add guidance", to guidance that exists as well as to guidance you propose.

**Four questions help you judge a piece of guidance.** They need no written answer.

- What is it for?
- What is known about that benefit: does the text show it, do you expect it, or did a run show it?
- What does it cost in every run? Count the work it causes and the choices it closes off, not only its words. "Make it small", said of a reproduction in `fix`, is short and can take considerable investigation.
- What is the least that still obtains the benefit?

**Required, effective and necessary are three different things.** In `specify`, the specification requires that each requirement is examined for who may do it, its limits, how it fails and what it affects. That binds. That the present way of examining works well is a reason to keep its benefit. Neither the requirement nor the good result shows that this way is the only or the best one. You may ask that question; another way is a revision of the working method.

**Match the freedom you leave to the task:**

| The task | Give |
| --- | --- |
| Several ways are good, and judgment finds the best one | The outcome, how to tell that it is reached, and what to look out for |
| One way is usually better | That way as the default, and when to leave it |
| A step depends on another, a mistake is costly or cannot be undone, or a program or another skill relies on the exact form | The exact order, command, format or wording |

**A method earns its place** for example where:

- the agent would fall short without noticing, because the result looks finished. `specify` teaches where to look for a missing case, since a specification with a gap reads like one without;
- it reaches the same result with clearly less investigation, or carries the agent's judgment to a case nobody described.

**Prescribing too much shows in behavior, not only in size.** Agents follow a form literally. One sentence added to `migrate` against a rare failure made it stop on a case it had handled before. So ask of each new restriction which valid approach it rules out, and what it does on the neighboring case that needs no restriction.

**That a step's criterion can be met without the method does not show that the method adds nothing.** An agent can reproduce a defect and still leave a reproduction so large that finding the cause takes far longer.

## Rewording a passage

Applies "What an edit keeps" and "When you word it".

**What makes a passage hard to read** is usually one of these: several obligations chained by semicolons; branches written as ellipses after a colon; a passive that hides who acts; "it", "that" or "one" pointing back over a distance; a saying that stands for a rule.

> **Dense:** "What would take too much, or is not yours to do, is told: what it would show, what it takes, what follows if it stays open, whether you advise it."
>
> **Direct:** "If a check would take too much or is not yours to make, tell the user what it would show, what it takes, what follows if it stays open, and whether you advise it."

The second names the condition, the action and who is told, for 16 characters more. Clarity does not have to cost much.

**What can carry meaning:** who acts, when, on what, how far it reaches, what is excepted, how strongly it binds; also order, prerequisites, expected outcome, required evidence, what happens on failure, and recovery. A heading or an introductory phrase can carry such a part for everything under it.

**The deletion test.** Take a phrase out and read the rest literally. Could an agent now act earlier, on fewer items, for somebody else, on weaker evidence or after a failure? Then the phrase carries behavior and stays.

> **Original:** "Before you begin writing any records, make sure you have validated every record in the batch. If any fail validation, report all records that failed and leave the entire batch unwritten."
>
> **Lost:** "Validate and write each record. Report errors." A valid first record is now written although the second one fails.
>
> **Kept:** "Validate every record before the first write. If any fail, report all of them and write none."
>
> **Restricted:** the kept version with "Ask before writing a valid batch." Nothing is lost, and an approval nobody agreed is added.

**Match the wording to what goes wrong:**

| What goes wrong | Wording that addresses it |
| --- | --- |
| A forbidden action happens | Name the action and the safe alternative |
| The output has the wrong shape | Say what its reader needs from it |
| Something is left out | Ask for it where it is produced |
| A new case is misjudged | Give the reason once, so that it carries over |
| A prerequisite is missed | Move it before the action. A checklist at the end cannot prevent it |

## Choosing a form

Applies "Which form?".

**The question that decides:** are the action, its scope, its conditions and its consequence easy to understand and apply, with no distinction lost?

**The form in which you analyze a decision need not be the one you write.** Lay a tangled branch out as a table to find the cases it leaves out or covers twice. The instruction may then be two sentences.

**Say how conditions combine wherever it matters.** No form says it by itself: a table does not show whether one row applies or several, and "any of" does not say that the first match wins.

| Meant is | Write, for example |
| --- | --- |
| All must hold | "when all of these hold" |
| At least one must hold | "when at least one of these holds" |
| Exactly one holds | "exactly one of these applies" |
| The first match wins | "take the first that applies", numbered |
| Every match applies | "each part follows its own row" |
| A later decision depends on an earlier one | the later one indented under the earlier one |

A sentence of the form "A, B or, without X, C, and D" is the shortest way to write four conditions and leaves open what "or" and "and" join. A list or a block settles it for a few bytes more.

**Pseudocode** fits branches with nesting or precedence. Keep it readable for people, with words for conditions and no syntax of a programming language:

```text
Report every missing row and every conflict.

If rows are missing: mark the batch incomplete.
Else if there are conflicts: mark it blocked.
Else: mark it clear.
```

Collecting stands before deciding here. With "else" in the first line, a batch with missing rows would hide its conflicts. Use "else" only where the earlier branch rules the later action out. If nobody has decided which case goes first, that is a question, not a matter of form.

**Signs that a form strains.** They are reasons to look, not rules:

- a table cell with several sentences, an exception or a required read inside it. Let the table name the situation, and put the procedure below it;
- a column that says "either" in most rows;
- a numbered list whose items have no order;
- the same exception repeated on several items.

A table of two rows, a numbered list that shows precedence, or a short exception beside its rule can each be right.

**Examples** are copied closely, in shape as well as in content. Show the smallest case that tells two plausible actions apart. For judgment, a pair in which one fact changes teaches most. Check that the example meets every rule around it and quietly decides nothing the rules leave open.

## Loading on demand

Applies "Where it stands".

**What decides is relevance and reliable selection:** is the text irrelevant to a good part of the runs, and can the agent tell that it needs the text before it needs it? How often a path is taken matters less. A short procedure can stay in the skill although it is rarely used, and a long one can move out although it is used often.

**Weigh, by judgment and without a calculation:**

- how much irrelevant text a run is really spared;
- what the other paths share with the text;
- what happens if the read is skipped, incomplete, fails or is lost later;
- what the extra read and the indirection cost. A file that every run opens has moved the cost and added a read.

Both directions can be an improvement: moving a routine out, and bringing back what every run needs.

**Before you move a routine out, establish what belongs to it alone,** what it shares and which other paths rely on it. Headings do not show that. In `close`, "Discarding" uses parts of "Consolidating".

**What the criteria ask to keep in the skill** works when the agent recognizes the need by something it can observe, and when the call says whether the file is to be read in full. `implement` does this for a check that cannot show its result: the skill names the situation, forbids ticking the task and changing the check, and says to read `further-check.md` before adding another one. The file holds the procedure and an example.

**Why no summary:** an agent that has one tends to follow it and skip the file.

| Weak call | Why |
| --- | --- |
| "For more detail, see X." | Required or optional? When? |
| "Read X when the result seems unusual." | Nothing to observe |
| "Read X if two attempts disagree", where only X explains how to tell attempts apart | The condition cannot be recognized without the file |
| "Follow X, then continue." | No result to go on with, and nothing for the case that X is missing |

The file itself works for a reader who has lost the skill's text. It does not send the reader on through further files.

## Compaction

Applies "Where it stands". After a long session a coding agent may keep only part of a skill, usually its beginning, and none of the files the skill had it read. How much it keeps differs between agents and is not known exactly, so rely on no number.

**Three things to keep apart:**

- **Orientation:** the agent still knows which activity it carries out, who decides and what it must not do. This is why `Who is working` and `What holds throughout` stand first.
- **Recovery:** it can get back the instructions it lacks. A file with a name and a clear moment of use can be read again.
- **Continuation:** it can tell from the project's files what was done, what still holds and what is open. So decisions and results are written when they arise.

**When you change the beginning of a skill or how it resumes,** ask what an agent would do that has only the beginning and the files. Completion criteria repeated at both ends of a skill, or extra reads in every run, are no good answer: every run pays for them.

## What a case shows

Applies "What you may claim". How runs are designed, approved and graded stands in [Testing Hive](testing.md) and the [evaluation guide](../evals/README.md).

**A case protects a behavior only if losing the behavior would make it fail.** Before you rely on one, name the wrong action you are worried about and ask whether the case could pass with it.

**Look for both kinds of failure:** required behavior that is lost, and behavior that should stay possible and is now prevented: a needless stop, question, approval or investigation. The second shows on neighboring cases that need no restriction, and in what a run costs.

**Ask whether the improvement came about,** and not only whether nothing broke. A revision can keep every obligation, pass every case and achieve little.

**Effort is what a run did:** what it read, called and wrote, how often it retried, and what the user had to do. Compare it on the same cases before and after, up to a comparable point, and count the work of subagents. A run that skipped required work looks cheap.
